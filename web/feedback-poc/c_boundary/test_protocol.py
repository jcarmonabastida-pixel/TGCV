"""Focused protocol regressions for the new mediator."""
import json
import unittest

from mediator import Session, validated_sse, worker_output
from protocol import EXPECTED_WITNESS, NAMESPACE, Rejected, TOOL


def stream(item, other=None):
    events = [{"type": "response.output_item.done", "output_index": 0, "item": item},
              {"type": "response.completed", "response": {
                  "id": "test", "status": "completed", "output": [other if other is not None else item]}}]
    return b"".join(b"data: " + json.dumps(event).encode() + b"\n\n" for event in events)


def call(offset=0):
    return {"type": "function_call", "namespace": NAMESPACE, "name": TOOL,
            "call_id": "call", "id": "item", "arguments": json.dumps({"operation": "read_fixture", "offset": offset})}


class ProtocolTests(unittest.TestCase):
    def test_native_call_and_mismatched_terminal(self):
        with self.assertRaises(ValueError):
            validated_sse(stream(call() | {"namespace": "native", "name": "apply_patch"}))
        with self.assertRaisesRegex(Rejected, "sse-item-mismatch"):
            validated_sse(stream(call(), call(1)))

    def test_undiscovered_command_and_duplicate_json(self):
        with self.assertRaisesRegex(Rejected, "tool-before-discovery"):
            Session().accept(stream(call()))
        item = call() | {"arguments": '{"operation":"read_fixture","offset":0,"offset":1}'}
        with self.assertRaisesRegex(Rejected, "duplicate-key"):
            validated_sse(stream(item))

    def test_witness_bound_to_offset_and_policy(self):
        witness = {"offset": 0, "hex": "6162", "more": False, "isolation": EXPECTED_WITNESS}
        envelope = [{"type": "input_text", "text": "Wall time: 0.1 seconds\nOutput:"},
                    {"type": "input_text", "text": json.dumps(witness)}]
        self.assertIn("6162", worker_output(envelope, call())[0]["text"])
        with self.assertRaisesRegex(Rejected, "broker-witness"):
            worker_output(envelope, call(1))
        envelope[1]["text"] = "PT0 broker linux-002-policy-unavailable"
        with self.assertRaisesRegex(Rejected, "broker-linux-policy-unavailable"):
            worker_output(envelope, call())


if __name__ == "__main__":
    unittest.main()
