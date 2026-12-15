
import asyncio
import json
import statistics
import time
from pathlib import Path

import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import asyncio
import json
import statistics
import time

from app.agent import answer_question
from app.tracing import flush_traces

from app.agent import answer_question
from app.tracing import flush_traces

QUESTIONS = [
    "What is the refund period?",
    "How long does delivery take?",
    "How do I reset my password?",
    "What is the refund period?",
    "How long does delivery take?",
    "How do I reset my password?",
    "What is the refund period?",
    "How long does delivery take?",
    "How do I reset my password?",
    "What is the refund period?"
]

async def run_benchmark():
    latencies = []
    successful = 0
    total_tokens = 0

    for question in QUESTIONS:
        start = time.perf_counter()

        try:
            result = await answer_question(question)
            successful += 1
            total_tokens += (
                result["input_tokens"]
                + result["output_tokens"]
            )
        except Exception as error:
            print("Request failed:", error)

        elapsed = (time.perf_counter() - start) * 1000
        latencies.append(elapsed)

    flush_traces()

    ordered = sorted(latencies)
    p95 = ordered[
        max(0, __import__("math").ceil(0.95 * len(ordered)) - 1)
    ]

    metrics = {
        "total_requests": len(QUESTIONS),
        "successful_requests": successful,
        "success_rate": successful / len(QUESTIONS) * 100,
        "average_latency_ms": statistics.mean(latencies),
        "p95_latency_ms": p95,
        "total_tokens": total_tokens,
        "cost_per_task": None,
        "latencies_ms": latencies
    }

    Path("results").mkdir(exist_ok=True)

    with open("results/metrics.json", "w") as file:
        json.dump(metrics, file, indent=4)

    print(json.dumps(metrics, indent=4))


if __name__ == "__main__":
    asyncio.run(run_benchmark())
