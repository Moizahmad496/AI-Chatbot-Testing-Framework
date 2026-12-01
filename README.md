# AI Chatbot Testing Framework

A Python-based automated testing framework for evaluating AI chatbot responses using **Pytest, Ollama, and LLM-as-a-Judge**.

## Project Overview

This project tests a customer-support chatbot to identify hallucinations, incorrect policy information, and unsupported claims. It uses an AI evaluator to assess chatbot responses against documented business policies.

## Tech Stack

- Python
- Pytest
- Ollama (Local LLM)
- Requests
- Git

## Key Testing Scenarios

- Detects fabricated discounts and promotions.
- Identifies unsupported delivery promises.
- Detects incorrect or contradictory policies.
- Identifies invented refund requirements.
- Validates correct refund policy responses.
- Accepts safe responses when information is unavailable.

## Project Structure

```text
AI-Chatbot-Testing-Framework/
├── app/
│   ├── chatbot.py
│   ├── evaluator.py
│   ├── evaluator_prompt.txt
│   └── system_prompt.txt
├── tests/
│   ├── test_chatbot.py
│   └── test_evaluator.py
├── reports/
├── test_data/
├── run_chatbot.py
├── run_evaluator.py
├── requirements.txt
└── README.md
```

## Setup and Installation

1. Clone the repository:

   ```bash
   git clone <YOUR-GITHUB-REPOSITORY-URL>
   ```

2. Navigate to the project directory:

   ```bash
   cd AI-Chatbot-Testing-Framework
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Ensure Ollama is installed and running with the model configured in the application.

## Running Tests

Execute the complete test suite:

```bash
python -m pytest -v
```

## Current Test Results

**9 tests passing**

The framework currently includes tests for both chatbot behavior and evaluator accuracy.

## Project Goals

- Explore AI-driven software testing.
- Evaluate LLM-generated responses.
- Detect hallucinations and unsupported information.
- Build reliable automated testing workflows for AI-powered applications.
