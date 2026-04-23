# Token Calculator

A tool to compare how different LLMs tokenize the same text across multiple languages — English, Hindi, Spanish, and Arabic.

## Why This Matters

Token count directly affects:
- **API cost** — you're billed per token
- **Context window usage** — fewer tokens = more text fits
- **Multilingual efficiency** — older tokenizers fragment non-Latin scripts, inflating counts

---

## Repository Structure

```
token-calculator/
├── import tiktoken.py   # Token counts for OpenAI models (GPT-3.5, GPT-4, GPT-4o)
├── meta-mistral.py      # Token counts for Meta/Mistral models via HuggingFace
└── Result.md            # Full results + analysis
```

---

## Scripts

### 1. `import tiktoken.py` — OpenAI Models

Uses the [`tiktoken`](https://github.com/openai/tiktoken) library to count tokens for:

| Model | Encoding |
|-------|----------|
| gpt-3.5-turbo | cl100k_base |
| gpt-4 | cl100k_base |
| gpt-4o | o200k_base |

**How it works:**
```python
encoding = tiktoken.get_encoding("cl100k_base")
tokens = encoding.encode(text)
return len(tokens)
```

No API key or internet access needed — tiktoken runs fully offline.

**Run:**
```bash
pip install tiktoken
python "import tiktoken.py"
```

---

### 2. `meta-mistral.py` — HuggingFace Models

Uses the [`transformers`](https://huggingface.co/docs/transformers) library to load tokenizers for:

| Model | HuggingFace ID |
|-------|----------------|
| llama-3.1-8b | meta-llama/Meta-Llama-3.1-8B |
| mistral-v0.3 | mistralai/Mistral-7B-v0.3 |
| mistral-nemo | mistralai/Mistral-Nemo-Base-2407 |

**How it works:**
```python
tokenizer = AutoTokenizer.from_pretrained(model_id, token=HF_TOKEN)
tokens = tokenizer.encode(text)
```

**Requirements:**
- HuggingFace account with access to gated models (Llama requires Meta license approval)
- `HF_TOKEN` environment variable set

**Run:**
```bash
pip install transformers
export HF_TOKEN=your_token_here
python meta-mistral.py
```

To get your token: [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

To request Llama access: [huggingface.co/meta-llama/Meta-Llama-3.1-8B](https://huggingface.co/meta-llama/Meta-Llama-3.1-8B)

---

## Results

| Language | gpt-3.5 | gpt-4 | gpt-4o | llama-3.1-8b | mistral-v0.3 | mistral-nemo |
|----------|---------|-------|--------|--------------|--------------|--------------|
| English  | 46 | 46 | 46 | 47 | 48 | 48 |
| Hindi    | 185 | 185 | 59 | 90 | 184 | 67 |
| Spanish  | 70 | 70 | 54 | 71 | 74 | 56 |
| Arabic   | 113 | 113 | 67 | 70 | 149 | 57 |

---

## Key Findings

**GPT-4o and Mistral-Nemo are far more efficient for non-English text.**
Both use larger vocabularies (~200k tokens) with better multilingual subword coverage. Hindi drops from 185 tokens (GPT-3.5) to just 59 (GPT-4o) — a 3× reduction.

**GPT-3.5 and GPT-4 share the same tokenizer (`cl100k_base`)**, so their counts are always identical.

**Hindi and Arabic are expensive in older models** because Devanagari and Arabic scripts have complex ligatures that older tokenizers split into many small units.

**Practical impact:** If you're building a multilingual app, GPT-4o or Mistral-Nemo will cost significantly less and fit more content in the context window for non-English languages.

---

## Prerequisites

```bash
pip install tiktoken transformers
```

For HuggingFace models, also set:
```bash
export HF_TOKEN=your_huggingface_token
```
