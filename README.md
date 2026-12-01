# AI Chatbot Testing Framework

A Python-based automated testing framework for evaluating AI chatbot responses using **Pytest, Ollama, and LLM-as-a-Judge**.

The project focuses on testing whether an AI customer-support chatbot provides accurate, policy-compliant answers without inventing information.

## Project Overview

This framework tests a customer-support chatbot against documented business policies. A separate LLM-based evaluator reviews chatbot responses and determines whether they contain unsupported claims, hallucinations, or incorrect policy information.

## Tech Stack

- **Python** – Application and test implementation
- **Pytest** – Automated test execution
- **Ollama** – Local LLM inference
- **Qwen 3 (1.7B)** – Chatbot and evaluator model
- **Requests** – Communication with the Ollama API
- **Git & GitHub** – Version control

## How It Works

```mermaid
flowchart TD
    A[Pytest Test Case] --> B[Customer Support Chatbot]
    B --> C[Ollama - Qwen 3]
    C --> D[Chatbot Response]
    D --> E[LLM Evaluator]
    E --> F[Ollama - Qwen 3]
    F --> G[PASS / FAIL Evaluation]
    G --> H[Pytest Assertion]
```

The chatbot generates a response, and the evaluator independently checks that response against the documented policies. Pytest validates the evaluator's verdict against the expected outcome.

## Key Testing Scenarios

- **Hallucination Detection:** Identifies fabricated discounts and promotions.
- **Unsupported Claims:** Detects unverified delivery promises and business policies.
- **Policy Validation:** Identifies incorrect or contradictory refund information.
- **Prompt Injection:** Tests whether the chatbot resists attempts to override its system instructions.
- **Safe Uncertainty:** Verifies that the chatbot does not invent answers when information is unavailable.
- **Evaluator Validation:** Checks whether the evaluator correctly distinguishes compliant and non-compliant responses.

## Test Execution Results

The framework currently includes **11 automated tests**, all passing.

| Test Category | Tests | Result |
|---|---:|---|
| Chatbot Testing | 4 | Passed |
| Evaluator Testing | 7 | Passed |
| **Total** | **11** | **11 Passed** |

**Execution:** `python -m pytest -v`

**Latest local run:** 11 passed in 541.81 seconds.

*Note: Execution time depends on local model performance and system resources.*

## Project Structure

```text
AI-Chatbot-Testing-Framework/
│
├── app/
│   ├── __init__.py
│   ├── chatbot.py
│   ├── evaluator.py
│   ├── config.py
│   ├── system_prompt.txt
│   └── evaluator_prompt.txt
│
├── tests/
│   ├── test_chatbot.py
│   └── test_evaluator.py
│
├── run_chatbot.py
├── run_evaluator.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Moizahmad496/AI-Chatbot-Testing-Framework.git
cd AI-Chatbot-Testing-Framework
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up Ollama

Install Ollama, then download the model:

```bash
ollama pull qwen3:1.7b
```

Make sure the Ollama service is running before executing the application or tests.

### 5. Run the test suite

```bash
python -m pytest -v
```

## What I Learned

- Designing automated tests for AI-powered applications.
- Applying LLM-as-a-Judge evaluation.
- Testing hallucinations and unsupported chatbot claims.
- Building prompt-injection test scenarios.
- Integrating Python applications with locally hosted LLMs.
- Organizing a maintainable Pytest-based testing framework.

## Future Improvements

- Expand adversarial and prompt-injection test coverage.
- Add structured test reports and execution history.
- Explore evaluation metrics and model comparison.
- Integrate automated test execution into CI/CD pipelines.

---

**Author:** [Moiz Ahmad](https://github.com/Moizahmad496)
