# Antigravity Image CLI

All comic images are generated with the local `antigravity` CLI.

## Detection

Run `scripts/env_check.py`. It checks:

- `antigravity` executable exists
- `antigravity --help` responds
- optional PDF backends
- helper scripts

If `antigravity_ready` is false, stop image generation.

## Preferred Invocation

Use the wrapper script from the skill directory:

```bash
python3 scripts/run_antigravity_image.py \
  --prompt-file comic/{slug}/prompts/00-cover-{slug}.md \
  --output comic/{slug}/00-cover-{slug}.png \
  --aspect 3:4
```

The wrapper defaults to:

```bash
antigravity image generate --prompt-file {prompt_file} --output {output} --aspect {aspect}
```

If the installed CLI uses different syntax, set `ANTIGRAVITY_IMAGE_CMD` to a command template with placeholders:

```bash
ANTIGRAVITY_IMAGE_CMD='antigravity generate-image --input {prompt_file} --out {output} --ratio {aspect}'
```

Supported placeholders: `{prompt_file}`, `{output}`, `{aspect}`.

## Prompt Handling

The wrapper extracts the text under `## Generation Prompt` from each markdown prompt file. If that section is missing, it sends the full file content.

Never generate an image from an unsaved prompt. The prompt file is the reproducibility record.

## Retry Policy

On the first failure, create a simplified prompt file next to the original:

```text
prompts/NN-{type}-{slug}.retry.md
```

The retry prompt must preserve:

- page title
- visible Chinese text
- core characters
- panel count or single-cover composition
- aspect ratio
- selected art style and tone

On the second failure, ask whether to skip this page or stop.
