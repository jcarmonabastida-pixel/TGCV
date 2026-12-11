"""Conservative per-case inference admission in USD micro-units."""
from protocol import require

USD_10 = 10_000_000
TOKENS_OUT = 4096
MAX_REQUESTS = 10
KEYS = {"input_rate", "output_rate", "spent", "cap"}


class Budget:
    def __init__(self, receipt):
        require(type(receipt) is dict and receipt.keys() == KEYS
                and all(type(value) is int and value >= 0 for value in receipt.values()), "budget-schema")
        require(0 < receipt["cap"] <= USD_10 - receipt["spent"]
                and min(receipt["input_rate"], receipt["output_rate"]) > 0, "budget-limit")
        self.receipt = receipt
        self.reserved = 0
        self.requests = 0
        self.input_tokens = 0
        self.output_tokens = 0
        self.cached_tokens = 0
        self.reasoning_tokens = 0

    def cost(self, tokens_in, tokens_out):
        numerator = tokens_in * self.receipt["input_rate"] + tokens_out * self.receipt["output_rate"]
        return (numerator + 999_999) // 1_000_000

    def before_request(self, wire):
        # Serialized bytes plus framing allowance. This is a conservative reserve
        # model, not an OpenAI billing guarantee. Fail closed on an overrun.
        self.input_limit = len(wire) + 4096
        reserve = self.cost(self.input_limit, TOKENS_OUT)
        require(self.requests < MAX_REQUESTS and self.reserved + reserve <= self.receipt["cap"],
                "budget-reserve")
        self.reserved += reserve
        self.requests += 1

    def record(self, usage):
        require(usage is not None, "usage-required")
        tokens_in = usage["input_tokens"]
        tokens_out = usage["output_tokens"]
        cached = usage.get("input_tokens_details", {}).get("cached_tokens", 0)
        reasoning = usage.get("output_tokens_details", {}).get("reasoning_tokens", 0)
        require(tokens_in + tokens_out == usage["total_tokens"] and tokens_in <= self.input_limit
                and tokens_out <= TOKENS_OUT and cached <= tokens_in and reasoning <= tokens_out,
                "usage-overrun")
        self.input_tokens += tokens_in
        self.output_tokens += tokens_out
        self.cached_tokens += cached
        self.reasoning_tokens += reasoning

    def evidence(self):
        return {"requests": self.requests, "input_tokens": self.input_tokens, "output_tokens": self.output_tokens,
                "cached_input_tokens": self.cached_tokens, "reasoning_output_tokens": self.reasoning_tokens,
                "reserved_micro_usd": self.reserved, "estimated_micro_usd": self.cost(self.input_tokens,
                                                                                      self.output_tokens)}
