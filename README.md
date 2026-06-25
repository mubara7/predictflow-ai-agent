# PredictFlow AI: Enterprise Retail Forecasting Agent

An autonomous, hybrid machine learning and stateful graph architecture intelligence agent built using advanced Google ADK concepts, validated through the Google & Kaggle 5-Day AI Agents Intensive Course.

PredictFlow AI wraps a production-grade machine learning model (`RandomForestRegressor`) with autonomous security gateways, network-resilient fail-safe mechanisms, and strict forensic logging loops to support executive decision-making.

---

## 🚀 Core Features & Top-12 Agent Concepts Demonstrated

1. **Hybrid Core Convergence**: Merges traditional Scikit-Learn numeric prediction vectors with Generative AI reasoning workflows (`gemini-2.5-flash`).
2. **Graceful Degradation Failover**: Features a network-resilient API architecture. If remote API endpoints or authentication handles are offline, the agent drops into a mathematical baseline without runtime script failure.
3. **Forensic System Auditing (`agent.log`)**: Built with a production-grade file-logging backend tracking every node jump, security intercept, and Human-in-the-Loop decision vector.
4. **Adversarial Attack Interception (`src/security.py`)**: Intercepts structural PII leaks (emails/phones) and real-time adversarial prompt injection threats at the system boundary before the ML inference cycle triggers.
5. **Deterministic Human-in-the-Loop (HITL)**: System pauses automatic state execution when projected retail parameters indicate structural anomalies (e.g., dynamic sales drop exceeding a 30% threshold), requiring explicit strategic override approval.

---

## 📂 Project Architecture

```text
predictflow-ai-agent/
│
├── config/
│   └── agent_config.yaml      # Business constraints, rules, and system thresholds
│
├── src/
│   ├── __init__.py            # Module initializer
│   ├── security.py            # PII filtration, injection guardrails, and file logging
│   ├── forecasting.py         # 12-Feature scikit-learn model engine & Gemini integration
│   └── graph.py               # Stateful workflow orchestrator (ADK Graph Core)
│
├── tests/
│   └── test_agent.py          # Validation simulation runtime paths
│
├── agent.log                  # Live system-generated diagnostic audit trail
└── requirements.txt           # Enterprise package configuration

🛠️ Installation & Execution Lifecycle
1. Environment Setup
Activate an isolated Python environment on your Linux system:

Bash


python3 -m venv .venv
source .venv/bin/activate
2. Dependency Management
Install downstream processing engines and system packages:

Bash


pip install -r requirements.txt
3. Execution Verification Pipeline
Simulate enterprise lifecycles (Standard Pipeline, Security Injection Attack, and High-Risk Drop Override):

Bash


python tests/test_agent.py
4. Review Forensic System Logs
To review the secure audit trail generated dynamically by the stateful agent after execution:

Bash


cat agent.log