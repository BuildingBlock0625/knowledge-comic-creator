#!/usr/bin/env python3
import argparse
import os
import shlex
import subprocess
from pathlib import Path


DEFAULT_TEMPLATE = "antigravity image generate --prompt-file {prompt_file} --output {output} --aspect {aspect}"


def extract_generation_prompt(prompt_file):
    text = Path(prompt_file).read_text(encoding="utf-8")
    marker = "## Generation Prompt"
    if marker not in text:
        return text.strip()
    return text.split(marker, 1)[1].strip()


def main():
    parser = argparse.ArgumentParser(description="Generate one comic image with antigravity CLI.")
    parser.add_argument("--prompt-file", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--aspect", default="3:4")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    prompt = extract_generation_prompt(args.prompt_file)
    if not prompt:
        raise SystemExit(f"Empty generation prompt: {args.prompt_file}")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    template = os.environ.get("ANTIGRAVITY_IMAGE_CMD", DEFAULT_TEMPLATE)
    values = {
        "prompt": shlex.quote(prompt),
        "prompt_file": shlex.quote(str(Path(args.prompt_file))),
        "output": shlex.quote(str(output)),
        "aspect": shlex.quote(args.aspect),
    }
    rendered = template.format(**values)
    if "{prompt}" in template:
        rendered = template.format(
            prompt=shlex.quote(prompt),
            prompt_file=shlex.quote(str(Path(args.prompt_file))),
            output=shlex.quote(str(output)),
            aspect=shlex.quote(args.aspect),
        )

    if args.dry_run:
        print(rendered)
        return

    subprocess.run(rendered, shell=True, check=True)


if __name__ == "__main__":
    main()
