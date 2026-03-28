# Katalon Agent Skills

Skills are folders of instructions, scripts, and resources that Claude loads dynamically to improve performance on specialized tasks. Skills teach Claude how to complete specific tasks in a repeatable way — like generating Katalon Studio test cases, configuring test suites, building API tests, or automating common workflows across Katalon products.

For more information on skills, check out:
- [What are skills?](https://support.claude.com/en/articles/12512176-what-are-skills)
- [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude)
- [How to create custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)
- [Agent Skills specification](https://agentskills.io)

# About This Repository

This repository contains agent skills for [Katalon](https://katalon.com) products. These skills help Claude understand Katalon's project structures, APIs, and testing patterns so it can assist you more effectively when building and maintaining test automation.

Current skills include:
- **[katalon-studio](./skills/katalon-studio)** — Test automation development in Katalon Studio: creating test cases, test objects, custom keywords, test suites, and more

We plan to expand this with skills for other Katalon products (TestOps, TestCloud, Runtime Engine) and specialized testing workflows (API testing, mobile testing, etc.).

## Community Contributions

We welcome skill contributions from the Katalon community. If you've built a skill that helps with Katalon workflows, please open a pull request. See [Creating a Skill](#creating-a-skill) below and use the [template](./template) as a starting point.

## Disclaimer

**These skills are provided for demonstration and educational purposes.** While some of these capabilities may be available in Claude, the implementations and behaviors you receive from Claude may differ from what is shown in these skills. Always test skills thoroughly in your own environment before relying on them for critical tasks.

# Skill Sets
- [./skills](./skills): Skills for Katalon products and testing workflows
- [./template](./template): Skill template for creating your own

# Installation

## Claude Code
Register this repository as a Claude Code plugin marketplace:
```
/plugin marketplace add katalon-studio-samples/skills
```

Then, to install a skill:
1. Select `Browse and install plugins`
2. Select the skill you want to install
3. Select `Install now`

After installing, use the skill by referencing it in your prompt. For example: "Use the Katalon Studio skill to create a new test case for the login flow."

## Claude.ai

To upload custom skills from this repository, follow the instructions in [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude#h_a4222fa77b).

## Claude API

You can upload custom skills via the Claude API. See the [Skills API Quickstart](https://docs.claude.com/en/api/skills-guide#creating-a-skill) for more.

# Creating a Skill

Skills are a folder with a `SKILL.md` file containing YAML frontmatter and instructions. Use the [template](./template) in this repository as a starting point:

```markdown
---
name: my-skill-name
description: A clear description of what this skill does and when to use it
---

# My Skill Name

[Add your instructions here that Claude will follow when this skill is active]

## Examples
- Example usage 1
- Example usage 2

## Guidelines
- Guideline 1
- Guideline 2
```

The frontmatter requires two fields:
- `name` — A unique identifier for your skill (lowercase, hyphens for spaces)
- `description` — A complete description of what the skill does and when to use it

The markdown body contains the instructions, examples, and guidelines that Claude will follow. For more details, see [How to create custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills).

# Partner Skills

Skills are a great way to teach Claude how to work with specific tools and platforms in the testing ecosystem. As we see great skills from partners, we'll highlight them here.

<!-- Add partner skills as they become available -->
<!-- - **Partner Name** - [Skill Description](link) -->
