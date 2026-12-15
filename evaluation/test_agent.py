
import asyncio
import json
from pathlib import Path

import pytest

from app.agent import answer_question
from app.tracing import flush_traces

DATASET = Path(__file__).with_name("dataset.json")

with open(DATASET, encoding="utf-8") as file:
    cases = json.load(file)


@pytest.mark.parametrize(
    "case",
    cases,
    ids=[item["id"] for item in cases]
)
def test_agent_evaluation(case):
    result = asyncio.run(
        answer_question(case["question"])
    )

    answer = result["answer"].lower()
    expected = case["expected"].lower()

    if case["category"] == "unknown":
        passed = (
            "don't know" in answer
            or "not found" in answer
        )
    else:
        passed = expected in answer

    assert passed, (
        f"{case['id']} failed. "
        f"Expected: {expected}. "
        f"Actual: {answer}"
    )

    flush_traces()
