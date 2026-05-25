---
name: knowledge-comic-creator
description: Use this skill when the user wants to turn Lark/Feishu content, a pasted article, tutorial, biography, concept note, or other text source into an original multi-page knowledge comic. The workflow uses lark-cli as the primary content data source, writes reproducible per-page prompts, generates images with the antigravity CLI, and can export local images, PDF, and optionally write results back to Lark.
metadata:
  short-description: Create knowledge comics from Lark content
---

# Knowledge Comic Creator

Create original multi-page knowledge comics from text content. Default output language is Chinese; image-generation prompts are always English.

## Non-Negotiables

- Use `lark-cli` as the first-choice content source when the user gives a Lark/Feishu URL, token, document name, wiki node, Base, Sheet, Drive file, chat, or message reference. See `references/lark-data-sources.md`.
- Use the `antigravity` CLI for image generation. Do not use platform image tools unless the user explicitly overrides this skill. See `references/antigravity-image-cli.md`.
- Before generating any image, write the complete prompt to `comic/{slug}/prompts/NN-{cover|page}-{slug}.md`.
- Keep user-facing discussion, progress, storyboard, character notes, and reports in Chinese by default. Keep the final `Generation Prompt` section in English, with required Chinese visible text quoted exactly.
- Do not paste long source content or generated prompt bodies into chat. Save artifacts to files and report paths.
- Step 2 style confirmation is required before new full comic generation. Partial workflows may skip it only when existing analysis/storyboard/prompt files already define the style.

## First Actions

1. Run `python3 scripts/env_check.py` from this skill directory once per session and cache the result in your reasoning.
2. If `antigravity_ready` is false, stop and tell the user `未检测到可用的 antigravity CLI，无法生成图片。`
3. If the request references Lark and `lark_cli_ready` is false, stop and tell the user to set up `lark-cli` authentication.
4. Resolve the source content:
   - Lark source: follow `references/lark-data-sources.md`.
   - Pasted/local source: save it as `comic/{slug}/source-{slug}.md`.
5. Parse options from the request: `--art`, `--tone`, `--layout`, `--aspect`, `--lang`, `--storyboard-only`, `--prompts-only`, `--images-only`, `--regenerate N`.

## Output Structure

Create all artifacts under `comic/{topic-slug}/`.

```text
comic/{topic-slug}/
├── source-{slug}.{ext}
├── analysis.md
├── storyboard.md
├── characters/
│   ├── characters.md
│   └── characters.png
├── prompts/
│   └── NN-{cover|page}-{slug}.md
├── NN-{cover|page}-{slug}.png
└── {topic-slug}.pdf
```

Slug rules: 2-4 lowercase kebab-case words. If the directory already exists, ask whether to regenerate storyboard, regenerate images, back up and fully regenerate, or cancel.

## Core Workflow

Use `references/workflow.md` for detailed step definitions.

1. **Analyze**: load preferences, fetch source, save `source-*`, create `analysis.md`, recommend page count and visual direction.
2. **Confirm**: show concise Chinese summary and ask for visual style, narrative focus, audience, outline review, and prompt review.
3. **Storyboard and Characters**: write `storyboard.md` and `characters/characters.md`.
4. **Prompt Files**: create one prompt markdown file per cover/page using `references/prompt-format.md`.
5. **Images**: generate character reference when useful, then generate each page through `scripts/run_antigravity_image.py`.
6. **Export**: if `pdf_ready`, run `scripts/merge_to_pdf.py comic/{slug}/`; optionally upload/write results back to Lark.
7. **Report**: provide a short Chinese completion report with file paths, page count, style, tone, aspect ratio, and skipped steps.

## Visual Options

Supported values:

- `--art`: `ligne-claire` default, `manga`, `realistic`, `ink-brush`, `chalk`, `minimalist`
- `--tone`: `neutral` default, `warm`, `dramatic`, `romantic`, `energetic`, `vintage`, `action`
- `--layout`: `standard` default, `cinematic`, `dense`, `splash`, `mixed`, `webtoon`, `four-panel`
- `--aspect`: `3:4` default, `4:3`, `16:9`
- `--lang`: `auto` default, `zh`, `en`, `ja`

Use `references/styles.md` for style/tone/layout/preset guidance and automatic recommendations.

## Partial Workflows

- `--storyboard-only`: create source, `analysis.md`, `storyboard.md`, and `characters/characters.md`; stop before prompts.
- `--prompts-only`: create analysis, storyboard, characters, and prompt files; stop before images.
- `--images-only`: read existing `prompts/`; generate images only; require an existing output directory.
- `--regenerate N`: update or reuse prompt files for the specified page numbers, regenerate images, then refresh PDF/Lark outputs.

## Preferences

Check preferences in this order:

1. `.skills/knowledge-comic-creator/EXTEND.md`
2. `$HOME/.skills/knowledge-comic-creator/EXTEND.md`

If no preferences exist, ask once for art preference, tone preference, and language. Save an `EXTEND.md` only after the user answers. See `references/preferences.md`.

## Failure Rules

- Unavailable PDF backend: skip PDF and still output images plus markdown artifacts.
- Missing PDF merge script: skip PDF.
- First antigravity image failure: retry once with a shorter prompt that preserves page title, visible Chinese text, characters, aspect ratio, and panel count.
- Second image failure: stop page generation and ask whether to continue with later pages.
- Lark permission or auth failure: report the exact failing command summary and ask the user to authorize or provide pasted content.
