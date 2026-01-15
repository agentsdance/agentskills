---
name: markdown-formatter
description: Format and improve Markdown documents. Use when the user needs to clean up markdown, fix formatting issues, or apply consistent styling.
---

# Markdown Formatter

Format and improve Markdown document structure and style.

## Formatting Rules

### Headings
```markdown
# Title (H1 - only one per document)

## Main Section (H2)

### Subsection (H3)

#### Detail (H4)
```

### Lists
```markdown
Unordered:
- Item 1
- Item 2
  - Nested item
  - Another nested

Ordered:
1. First step
2. Second step
3. Third step

Task list:
- [x] Completed task
- [ ] Pending task
```

### Code Blocks
````markdown
Inline: Use `const` instead of `var`.

Block with language:
```javascript
function hello() {
  console.log('Hello, World!');
}
```
````

### Tables
```markdown
| Header 1 | Header 2 | Header 3 |
|----------|:--------:|---------:|
| Left     | Center   | Right    |
| Data     | Data     | Data     |
```

### Links and Images
```markdown
[Link text](https://example.com)
[Link with title](https://example.com "Title")

![Alt text](image.png)
![Alt text](image.png "Image title")
```

### Blockquotes
```markdown
> This is a quote.
>
> It can span multiple paragraphs.
>
> — Author Name
```

## Style Guidelines

| Rule | Good | Bad |
|------|------|-----|
| Heading spacing | Blank line before/after | No spacing |
| List markers | Consistent (all - or all *) | Mixed markers |
| Line length | Max 80-100 chars | Very long lines |
| Trailing spaces | None | Spaces at end |
| Final newline | Yes | No |

## Markdown Linting

```bash
# Install markdownlint
npm install -g markdownlint-cli

# Run linter
markdownlint "**/*.md"

# Fix auto-fixable issues
markdownlint --fix "**/*.md"
```

## .markdownlint.json

```json
{
  "MD013": { "line_length": 100 },
  "MD033": false,
  "MD041": false
}
```
