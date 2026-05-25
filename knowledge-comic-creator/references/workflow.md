# Workflow Details

## Step 1: Setup and Analysis

Load preferences, fetch or save source content, detect language, and write `analysis.md`.

`analysis.md` should include:

- source summary
- target audience
- core theme
- key people/concepts/events
- narrative potential
- recommended page count
- recommended art/tone/layout/preset with reasons
- risks: factual sensitivity, copyright concerns, public figure likeness, missing context

Recommended page counts:

- short story or concept: 5-8 pages
- medium article/tutorial: 9-15 pages
- full biography/history: 16-25 pages

## Step 2: Required Confirmation

Ask once in Chinese:

1. Visual style: recommended option, `ligne-claire + neutral`, `ohmsha`, or custom
2. Narrative focus: biography, concept explanation, historical event, tutorial/guide
3. Audience: general readers, students, professionals, children
4. Review outline: yes/no
5. Review prompts: yes/no

Proceed only after the user answers.

## Step 3: Storyboard and Characters

Write `storyboard.md` with YAML metadata, cover design, and page-by-page scenes.

Each page should include:

- page number and title
- narrative purpose
- layout type
- panel list with action, setting, visual metaphor, dialogue, narration
- required visible text
- continuity notes

Write `characters/characters.md` with:

- recurring character names
- Chinese role descriptions
- consistent visual traits
- outfit/props
- expression range
- English character-reference prompt

Use stylized surrogate designs for public figures unless the user provides rights-cleared image direction.

## Step 4: Optional Outline Review

If requested, show only a concise page structure table and character list. Apply requested changes before generating prompts.

## Step 5: Prompt Files

Create prompt files from `references/prompt-format.md`. The final `## Generation Prompt` must be English, while visible comic text remains quoted Chinese.

## Step 6: Optional Prompt Review

If requested, show a compact table: page, title, visual idea, visible text, risk. Do not paste full prompts.

## Step 7: Image Generation

Generate `characters/characters.png` when a multi-page comic needs character consistency. It may be skipped for minimalist four-panel output.

Generate cover/page images sequentially so failures can be handled page by page.

Progress format:

```text
已生成 X/N：[页面标题]
```

## Step 8: Export

If `pdf_ready` is true:

```bash
python3 scripts/merge_to_pdf.py comic/{slug}/
```

If the user requested Lark write-back, upload images and create/update the Lark document after local files are complete.

## Step 9: Completion Report

Report in Chinese:

```text
漫画生成完成！
标题：[title] | 画风：[art] | 色调：[tone]
页数：[count] | 比例：[ratio] | 语言：[lang]
水印：[开启/关闭]

输出文件：
  comic/{slug}/
  ...
```
