# specgenius-laptop-recommender-Test-1-
SpecGenius — Rule-Based Laptop Recommendation Expert System (Core Inference Prototype)

An interactive web-based expert system prototype built with **Python** and **Streamlit** that uses **Forward-Chaining** inference logic to recommend optimal laptop hardware specifications across 26 academic programs and 3 budget tiers.

> **Note:** This repository contains my core rule-engine and Streamlit UI prototype contribution for our group expert system project.

## Key Features
- **Two-Phase Forward-Chaining Inference Engine:** Maps academic programs to software workloads (Rules 1–11) and combines workload with budget constraints to deduce exact CPU, RAM, storage, and GPU specifications (Rules 13–33).
- **Domain Heuristics & Safety Rules:** Enforces hardware compatibility checks (Rules 37–48), including mandatory NVMe SSDs, SO-DIMM upgradability warnings, VRAM minimums for Local LLMs, and automatic rejection of incompatible configurations (e.g., Unreal Engine 5 on a sub-RM2000 budget).
- **Explainable AI (`WHY` & `HOW` Modules):** Interactive explanation buttons clarifying why specific inputs are required and tracing the exact inference rules triggered for each recommendation.

## How to Run Locally
```bash
pip install streamlit
streamlit run app.py
