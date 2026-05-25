# Lark Data Sources

Use `lark-cli` as the content data layer. Prefer local authenticated CLI calls over browser scraping.

## Source Resolution

When the user provides a Lark URL or token, identify its type:

- Doc/Docx/Wiki document: fetch readable document content and metadata.
- Wiki node: resolve the node to the underlying object, then fetch content.
- Drive file: fetch metadata; download/import if it is a supported text, markdown, docx, pdf, sheet, or image-adjacent source.
- Base/Bitable: fetch selected records or views and convert rows to structured markdown.
- Sheet: export or read relevant ranges and convert to markdown tables.
- IM/chat/message: fetch the referenced message or search results, then save relevant content.

If the exact `lark-cli` command shape is unclear, run the relevant `lark-cli --help` subcommand first and adapt to the installed version. Do not guess destructively.

## Capture Rules

Save fetched source as `comic/{slug}/source-{slug}.{ext}` and include a metadata block at the top:

```markdown
---
source_type: lark
source_url: "..."
fetched_at: "YYYY-MM-DD HH:mm:ss"
lark_object_type: "docx|wiki|drive|base|sheet|im|unknown"
title: "..."
---
```

For Base or Sheet content, preserve column names and record identifiers where available. For chat content, preserve sender display names and timestamps unless privacy concerns require anonymization.

## Write-Back Outputs

Writing results back to Lark is optional and should be confirmed unless the user asked for it.

Recommended Lark output structure:

1. Title: `《{漫画标题}》知识漫画`
2. Cover image
3. Work info: style, tone, layout, aspect ratio, page count, generated time
4. Characters: descriptions plus character reference image when available
5. Pages: page title plus image per page
6. Reproducibility notes: selected options and path to local prompt files

If upload/write-back fails, keep local files as the source of truth and report the Lark failure clearly.
