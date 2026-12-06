# Assignment 1: Prompting for Scientific Conflict Detection

This repository contains the reference dataset, prompting scripts, and LLM outputs (`qwen/qwen3.8-27b` via Groq API) for detecting scientific conflicts across three curated paper pairs in NLP and AI Safety.

## Repository Structure

```text
assignment1-prompting/
├── data/
│   ├── pair1.json          # Contradictory results (ChatGPT in Education)
│   ├── pair2.json          # Methodological disagreement (CoT Reasoning vs. PlanBench)
│   └── pair3.json          # Replication failure (DetectGPT vs. Recursive Paraphrasing)
├── run_experiments.py      # Script to run Zero-Shot & Few-Shot Structured prompts
├── model_outputs.json      # Generated LLM responses for all three paper pairs
└── README.md               # Setup and reproduction instructions
```

## How to Run and Reproduce `model_outputs.json`

### 1. Prerequisites
Ensure Python 3.9+ is installed, then install the OpenAI Python SDK (used to interface with the Groq API endpoint):

```bash
pip install openai
```

### 2. Configure API Key
Obtain a free API key from [Groq Console](https://groq.com) and insert it into `run_experiments.py`:

```python
API_KEY = "YOUR_GROQ_API_KEY"
```

### 3. Execute the Experiment
Run the script to generate the reference JSON files and query `qwen/qwen3.8-27b` (`temperature=0`):

```bash
python run_experiments.py
```

This will automatically populate `data/pair1.json`–`pair3.json` and overwrite `model_outputs.json` with the reproduced outputs.
