# Katalon Agent Skills

[Agent skills](https://agentskills.io) are folders of instructions, scripts, and resources that coding agents load dynamically to improve performance on specialized tasks. Skills teach agents how to complete specific tasks in a repeatable way — like generating Katalon Studio test cases, configuring test suites, building API tests, or automating common workflows across Katalon products.

Skills follow an [open specification](https://agentskills.io/specification) supported by many coding agents including [Claude Code](https://claude.com/claude-code), [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli), and [OpenCode](https://opencode.ai).

For more information on skills, check out:
- [Agent Skills specification](https://agentskills.io)
- [Skill creation quickstart](https://agentskills.io/skill-creation/quickstart)

# About This Repository

This repository contains agent skills for [Katalon](https://katalon.com) products. These skills help coding agents understand Katalon's project structures, APIs, and testing patterns so they can assist you more effectively when building and maintaining test automation.

Current skills include:
- **[katalon-studio](./skills/katalon-studio)** — Test automation development in Katalon Studio: creating test cases, test objects, custom keywords, test suites, and more

We plan to expand this with skills for other Katalon products (TestOps, TestCloud, Runtime Engine) and specialized testing workflows (API testing, mobile testing, etc.).

## Community Contributions

We welcome skill contributions from the Katalon community. If you've built a skill that helps with Katalon workflows, please open a pull request. See [Creating a Skill](#creating-a-skill) below and use the [template](./template) as a starting point.

## Disclaimer

**These skills are provided for demonstration and educational purposes.** The implementations and behaviors you receive from your coding agent may differ from what is shown in these skills. Always test skills thoroughly in your own environment before relying on them for critical tasks.

# Skill Sets
- [./skills](./skills): Skills for Katalon products and testing workflows
- [./template](./template): Skill template for creating your own

# Installation

## Claude Code

Register this repository as a plugin marketplace:
```
/plugin marketplace add katalon-studio-samples/skills
```

Then, to install a skill:
1. Select `Browse and install plugins`
2. Select the skill you want to install
3. Select `Install now`

After installing, use the skill by referencing it in your prompt. For example: "Use the Katalon Studio skill to create a new test case for the login flow."

## GitHub Copilot CLI

Copilot CLI reads the same `.claude-plugin/marketplace.json` used by Claude Code.

**1. Register the marketplace:**

From the terminal:
```
copilot plugin marketplace add katalon-studio-samples/skills
```

Or from an interactive Copilot CLI session:
```
> /plugin marketplace add katalon-studio-samples/skills
```

**2. Browse available plugins:**
```
> /plugin marketplace browse katalon-agent-skills
```

**3. Install the skill:**
```
> /plugin install katalon-studio@katalon-agent-skills
```

You can verify the marketplace was added with:
```
> /plugin marketplace list
```

**Alternative: manual install.** You can also place skills directly in your project by copying a skill folder into `.github/skills/` or `.agents/skills/`:
```
cp -r skills/katalon-studio .github/skills/katalon-studio
```

For more details, see [Finding and installing plugins](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing) in the GitHub docs.

## OpenCode

OpenCode natively supports the [agent skills specification](https://agentskills.io). Copy a skill folder into any of these discovery locations:

**Project-level** (committed to your repo):
```
.opencode/skills/katalon-studio/SKILL.md
.agents/skills/katalon-studio/SKILL.md
.claude/skills/katalon-studio/SKILL.md
```

**Global** (available across all projects):
```
~/.config/opencode/skills/katalon-studio/SKILL.md
```

For example:
```
cp -r skills/katalon-studio .opencode/skills/katalon-studio
```

OpenCode does not support a plugin marketplace. Skills must be copied into one of the discovery directories above.

## Other Agents

Any coding agent that supports the [agent skills specification](https://agentskills.io) can use the skills in this repository. Copy the skill folder into the agent's skill discovery directory — typically `.agents/skills/` in your project root.

# Creating a Skill

Skills are a folder with a `SKILL.md` file containing YAML frontmatter and instructions. Use the [template](./template) in this repository as a starting point:

```markdown
---
name: my-skill-name
description: A clear description of what this skill does and when to use it
---

# My Skill Name

[Add your instructions here that the agent will follow when this skill is active]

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

The markdown body contains the instructions, examples, and guidelines that agents will follow. For more details, see the [skill creation quickstart](https://agentskills.io/skill-creation/quickstart).

# Partner Skills

Skills are a great way to teach coding agents how to work with specific tools and platforms in the testing ecosystem. As we see great skills from partners, we'll highlight them here.

<!-- Add partner skills as they become available -->
<!-- - **Partner Name** - [Skill Description](link) -->
