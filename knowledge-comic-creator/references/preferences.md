# Preferences

Preference file paths, in priority order:

1. `.skills/knowledge-comic-creator/EXTEND.md`
2. `$HOME/.skills/knowledge-comic-creator/EXTEND.md`

## First-Time Questions

Ask once in Chinese:

1. 画风偏好：自动选择（推荐） / ligne-claire / manga / realistic / 其他
2. 色调偏好：自动选择（推荐） / neutral / warm / dramatic / 其他
3. 语言：中文（推荐） / English / 自动检测

Watermark defaults to off. Layout defaults to automatic.

## Suggested EXTEND.md Schema

```markdown
---
art: auto
tone: auto
layout: auto
aspect: "3:4"
language: zh
watermark:
  enabled: false
  text: ""
character_presets: []
antigravity:
  command_template: ""
lark:
  write_back_default: false
---

# Knowledge Comic Creator Preferences

Use these defaults unless the user overrides them.
```

If `antigravity.command_template` is set, pass it through `ANTIGRAVITY_IMAGE_CMD` when calling `scripts/run_antigravity_image.py`.
