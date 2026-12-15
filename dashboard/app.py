
import json
from pathlib import Path

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Agent Observability Dashboard",
    layout="wide"
)

st.title("AI Agent Observability Dashboard")

metrics_path = Path("results/metrics.json")

if not metrics_path.exists():
    st.warning(
        "Run scripts/benchmark.py to generate metrics.json"
    )
    st.stop()

with open(metrics_path) as file:
    metrics = json.load(file)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Success Rate",
        f"{metrics['success_rate']:.1f}%"
    )

with col2:
    cost = metrics.get("cost_per_task")
    st.metric(
        "Cost per Task",
        "Not calculated" if cost is None else f"${cost:.6f}"
    )

with col3:
    st.metric(
        "p95 Latency",
        f"{metrics['p95_latency_ms']:.2f} ms"
    )

st.subheader("Execution Summary")

st.write("Total requests:", metrics["total_requests"])
st.write(
    "Successful requests:",
    metrics["successful_requests"]
)
st.write("Total tokens:", metrics["total_tokens"])

st.subheader("Request Latency")

latencies = metrics.get("latencies_ms", [])

if latencies:
    df = pd.DataFrame({
        "Request": range(1, len(latencies) + 1),
        "Latency (ms)": latencies
    })

    st.line_chart(
        df.set_index("Request")
    )

st.subheader("Raw Metrics")

st.json(metrics)
