"""Check the new C adapter's boundaries without rerunning the H05 suite."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock

from consume_c_terminal import BRANCH, REPOSITORY, consume

spec = spec_from_file_location("terminal_integration", Path(__file__).with_name("terminal-integration.py"))
gate = module_from_spec(spec)
sys.modules[spec.name] = gate
spec.loader.exec_module(gate)

SHA = "a" * 40
RECEIPT = {"case":"C01","workflow_id":31,"run_id":42,"artifact_id":53,"head_sha":SHA,
           "base_sha":"b"*40,"archive_digest":"sha256:"+"c"*64}
RUN = {"id":42,"workflow_id":31,"head_branch":BRANCH,"head_sha":SHA,"run_attempt":1,
       "event":"workflow_dispatch","status":"completed","conclusion":"success",
       "repository":{"full_name":REPOSITORY},"head_repository":{"full_name":REPOSITORY}}


class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.github = Mock()
        self.github.get_run.return_value = RUN
        self.github.get_head.return_value = SHA
        self.github.download_artifact.return_value = b"zip fixture"

    def test_running_never_reaches_artifact_listing(self):
        self.github.get_run.return_value = RUN | {"status":"in_progress","conclusion":None}
        with self.assertRaisesRegex(gate.Rejected,"run-identity"):
            consume(gate,self.github,RECEIPT,Path("."))
        self.github.list_artifacts.assert_not_called()
        self.github.download_artifact.assert_not_called()

    def test_initial_moved_head_stops_before_listing(self):
        self.github.get_head.return_value = "d"*40
        with self.assertRaisesRegex(gate.Rejected,"branch-head"):
            consume(gate,self.github,RECEIPT,Path("."))
        self.github.list_artifacts.assert_not_called()

    def test_attempt_change_after_download_prevents_integration(self):
        self.github.get_run.side_effect = [RUN,RUN | {"run_attempt":2}]
        with unittest.mock.patch.object(gate,"deliver",side_effect=self.deliver_fixture):
            with self.assertRaisesRegex(gate.Rejected,"run-identity"):
                consume(gate,self.github,RECEIPT,Path("."))

    def test_head_change_after_download_prevents_integration(self):
        self.github.get_head.side_effect = [SHA,"d"*40]
        with unittest.mock.patch.object(gate,"deliver",side_effect=self.deliver_fixture):
            with self.assertRaisesRegex(gate.Rejected,"branch-head-moved"):
                consume(gate,self.github,RECEIPT,Path("."))

    def test_success_is_provisional_and_c04_has_no_editable_paths(self):
        with unittest.mock.patch.object(gate,"deliver",side_effect=self.deliver_fixture) as delivery:
            result = consume(gate,self.github,RECEIPT | {"case":"C04"},Path("."))
        self.assertEqual(delivery.call_args.args[0].editable_paths,frozenset())
        self.assertEqual(result["state"],"provisional-needs-J04")
        self.github.download_artifact.assert_called_once_with(REPOSITORY,53)

    def deliver_fixture(self, review, checkout, get_run, list_artifacts, download_artifact):
        gate.verify_run(review,get_run(review.repository,review.run_id))
        assert download_artifact(review.repository,review.artifact_id) == b"zip fixture"
        return "e"*40


if __name__ == "__main__":
    unittest.main()
