#!/usr/bin/env python3
"""Token counter for local Ollama models. Usage: python token_counter.py <file> --model gemma3:4b"""

import argparse
import sys
import ollama
from rich.console import Console
from rich.table import Table

console = Console()

def count_tokens(text: str, model: str) -> int:
    r = ollama.generate(model=model, prompt=text, options={"num_predict": 0})
    return r.prompt_eval_count

def load_text(path: str) -> str:
    import ast
    content = open(path).read()
    if path.endswith(".py"):
        try:
            strings = [n.s for n in ast.walk(ast.parse(content))
                       if isinstance(n, ast.Constant) and isinstance(n.s, str) and len(n.s) > 50]
            if strings:
                return "\n\n".join(strings)
        except SyntaxError:
            pass
    return content

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="*")
    parser.add_argument("--model", "-m", nargs="+", default=["gemma3:4b"])
    args = parser.parse_args()

    sources = []
    if not args.files and not sys.stdin.isatty():
        sources = [("stdin", sys.stdin.read().strip())]
    else:
        sources = [(f, load_text(f)) for f in args.files]

    table = Table(title="Token Count", header_style="bold cyan")
    table.add_column("File"); table.add_column("Model"); table.add_column("Tokens", justify="right")

    for filename, text in sources:
        for model in args.model:
            with console.status(f"{model} / {filename}..."):
                tokens = count_tokens(text, model)
            table.add_row(filename, model, f"{tokens:,}")

    console.print(table)

if __name__ == "__main__":
    main()