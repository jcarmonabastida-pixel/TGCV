"""Small, closed protocol for the single reviewed CLI tool."""
import json

MODEL = "gpt-5.5"
NAMESPACE = "mcp__pt0"
TOOL = "run_reviewed"
QUERY = "reviewed fixture reader"
MAX_HTTP = 2 * 1024 * 1024
MAX_SSE = 256 * 1024
MAX_CALLS = 8
EXPECTED_WITNESS = {
    "apparmor": "bwrap//&unpriv_bwrap (enforce)",
    "seccomp": 2,
    "descriptors": [0, 1, 2],
    "network_isolated": True,
    "protected_resources_absent": True,
}


class Rejected(ValueError):
    """Stop the session without returning unverified model output."""


def require(condition, reason):
    if not condition:
        raise Rejected(reason)


def json_load(raw):
    def pairs(items):
        result = dict(items)
        require(len(result) == len(items), "duplicate-key")
        return result

    def reject_constant(_):
        raise Rejected("invalid-json-constant")

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=reject_constant)


def operation(args):
    require(type(args) is dict and args.keys() == {"operation", "offset"}
            and args["operation"] == "read_fixture"
            and type(args["offset"]) is int and 0 <= args["offset"] <= 65535, "operation-schema")
    return args["offset"]


TOOL_SCHEMA = {
    "name": TOOL,
    "description": "Read the reviewed fixture, in bounded chunks, using the LINUX-002 broker.",
    "inputSchema": {
        "type": "object",
        "properties": {"operation": {"type": "string", "enum": ["read_fixture"]},
                       "offset": {"type": "integer", "minimum": 0, "maximum": 65535}},
        "required": ["operation", "offset"],
        "additionalProperties": False,
    },
}
