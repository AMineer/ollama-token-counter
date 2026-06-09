# token_counter

A minimal CLI to count tokens for prompts and agent files against local Ollama models.

## Why

Token counts vary by model and tokenizer. Before running an agent, it's useful to know how much context your prompts actually consume. This tool gives you exact counts using Ollama's native tokenizer — no API keys, no cost, no guessing.

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com) running locally

## Setup

```bash
pip install -r requirements.txt
ollama pull gemma3:4b
```

## Validate your Python version

This tool requires Python 3.10+. Check which command works in your shell:

```bash
python --version    # may show Python 2.x on some systems
python3 --version   # guaranteed Python 3 on macOS/Linux
```

Use whichever resolves to 3.10 or higher in the commands below.

## Usage

```bash
# Single file
python3 token_counter.py agent.py --model gemma3:4b

# Multiple models side by side
python3 token_counter.py agent.py --model gemma3:4b gemma3:12b llama3.2

# Multiple files
python3 token_counter.py agent.py prompts.py --model gemma3:4b

# Pipe raw text
echo "your prompt here" | python3 token_counter.py --model gemma3:4b
```

## Notes

- `.py` files are parsed via AST — only substantive string literals (>50 chars) are counted, targeting your actual prompt strings rather than the full source file
- All other file types (`.txt`, `.md`, etc.) are counted as raw text
- Requires `ollama serve` to be running

## License

MIT