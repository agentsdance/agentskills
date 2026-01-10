# Agent Skills

A community repository for Claude Agent Skills.

## What Are Skills?

Skills are instruction sets that teach Claude how to handle specialized tasks. Each skill lives in its own folder with a `SKILL.md` file.

## Structure

```
skills/
└── your-skill-name/
    └── SKILL.md
```

## Submit a Skill

1. Create a folder in `skills/` with your skill name
2. Add a `SKILL.md` file (see `template/SKILL.md`)
3. Submit a pull request

## SKILL.md Format

```yaml
---
name: my-skill-name
description: What this skill does
---

# My Skill Name

[Instructions for Claude]
```

## Resources

- [What are Skills?](https://support.anthropic.com/en/articles/12512176-what-are-skills)
- [Creating Custom Skills](https://support.anthropic.com/en/articles/12512198-creating-custom-skills)
- [Anthropic Skills Repo](https://github.com/anthropics/skills)

## License

Apache 2.0
