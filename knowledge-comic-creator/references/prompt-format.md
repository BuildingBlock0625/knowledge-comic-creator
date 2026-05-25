# Prompt File Format

Use this exact markdown structure for every generated page prompt.

```markdown
# Page NN: [Title]

## Visual Style
Art: [art] | Tone: [tone] | Layout: [layout] | Aspect: [aspect]

## Character Reference
[Concise recurring character descriptions from characters/characters.md]

## Panel Breakdown
[Page storyboard with panel actions, dialogue, narration, required visible text]

## Generation Prompt
[English prompt for antigravity image generation]
```

## Generation Prompt Requirements

The English prompt should specify:

- comic page or cover
- aspect ratio
- selected art style, tone, palette, line quality
- page layout and panel count
- character continuity
- setting and actions
- visual metaphor
- visible Chinese text exactly inside quotes
- avoid: watermarks unless enabled, photoreal celebrity likeness unless authorized, unreadable tiny text, extra random text

Example visible text instruction:

```text
Include the Chinese narration box text exactly as: "机器并不会思考，它只是按照规则一步步移动。"
```

For pages with heavy text, reduce panel count or move explanations into narration boxes. Keep each speech bubble short.
