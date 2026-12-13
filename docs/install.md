# Install Macro Micro Planning

[README](../README.md) · [79 installer targets](agents.md) · [First project](walkthrough.md)

Choose **one** way to install. For a shared project, consider whether to distribute the skill with the repository or just share the generated Markdown records.

## Coding assistants

Use Node.js with npm and Git. Run these commands in your project terminal. On Windows, `npx.cmd` works if PowerShell restricts scripts.

```sh
# Check discovery without installing
npx skills add Tanjim-Noor/Macro-Micro-Planning --list

# Example project installation for Claude Code
npx skills add Tanjim-Noor/Macro-Micro-Planning --skill macro-micro-planning -a claude-code
```

Replace `claude-code` with the target below. Add `-g` for personal use across projects. Add `--copy` if your filesystem cannot use symbolic links. Check the [CLI options](https://github.com/vercel-labs/skills/blob/v1.10.1/docs/commands.md) if your version behaves differently.

| Assistant | Replace the ID with | How to start |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude-code` | Open the project and run `/macro-micro-planning` with your request |
| [OpenAI Codex](https://developers.openai.com/codex/skills/) | `codex` | Type `$macro-micro-planning` and your request in a new thread |
| [Grok Build](https://docs.grok.com/build/agents-window/skills) | `grok` | Use the Build CLI in the target project and request the skill by name |
| [Cursor](https://cursor.com/docs/context/skills) | `cursor` | Open Agent in the project and request the skill by name |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini-cli` | Start a fresh session in the trusted workspace and request the skill |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `github-copilot` | Use a skills-enabled agent in the target repository |
| OpenCode, Cline, Windsurf, Kiro CLI | `opencode`, `cline`, `windsurf`, `kiro-cli` | Select one ID and ask the agent to use macro-micro-planning |

For other clients use the [full registry table](agents.md). A local installation does not automatically transfer to a remote worker or cloud workspace. Install where the assistant actually runs.

## Chat apps

Download the [packaged skill ZIP](https://github.com/Tanjim-Noor/Macro-Micro-Planning/releases/latest/download/macro-micro-planning.zip). It contains one folder with SKILL.md and all supporting files. GitHub's source archive also includes repository documentation and an extra directory level.

### ChatGPT

Where enabled, open **Skills → Add → Upload from your computer**. Select the release package if your upload picker accepts it. Follow the scan and workspace review prompts. If the file format or account is unsupported, use the [file-based method](#file-based-method). Check [OpenAI's Skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for availability and permissions.

### Claude web and desktop

In **Customize → Skills**, choose the option to upload a skill, select the packaged ZIP and enable the skill. Your workspace may require code execution and file creation permissions. See [Claude's Skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Grok chat, Gemini chat and other chat interfaces

Grok Build and Gemini CLI have separate installation paths above. For chat products without a compatible skill importer, use the file-based method below. A model's name alone does not determine what files its host can access.

## File-based method

For a filesystem agent without npm, extract the packaged folder into a [supported directory](agents.md). Verify that the path ends in `macro-micro-planning/SKILL.md` and that `assets`, `references` and `scripts` sit beside it. With no skill discovery, point the agent directly at this file.

For text-only chat, share the [workflow](../skills/macro-micro-planning/assets/templates/workflow.md), the relevant [templates](../skills/macro-micro-planning/assets/templates), a sanitised project summary and existing planning records. If attachments are unavailable, paste the relevant Markdown. Try this prompt:

> Follow the attached planning workflow. Review the supplied project state and list missing decisions. Return the updated Markdown grouped by relative path, including a review and separate handoff only for work with evidence of completion. Tell me which files still need saving.

Without repository write access, save the returned files into the project. For a later session, supply the index, selected macro, current plan, latest review and handoff, decisions and relevant evidence. Remove secrets before uploading any project material.

## Upgrade project templates

Version 1.1 adds a short explanation at the top of plans, reviews and handoffs. Update your skill installation first. Existing projects keep their local rules until you choose to refresh them.

From the installed skill folder, replace `ROOT` with your project directory. Preview the changes first and review any local customisations before applying.

```sh
python scripts/initialize.py ROOT --upgrade
python scripts/initialize.py ROOT --upgrade --apply
python scripts/validate.py ROOT
```

The upgrade refreshes unmodified templates and managed instructions. It preserves existing plans and reviews. Older documents without an opening paragraph may produce a warning. For custom layouts, preserved local edits and the procedure without Python, follow the [upgrade guide](../skills/macro-micro-planning/references/migration.md#upgrade-an-existing-project-to-11).

## Verify, upgrade or remove

Ask the assistant to locate the skill and explain the completion rules without making edits. Expect a matching full review, separate handoff and synchronised records. If it fails, check the directory level, active workspace, trust settings and duplicate installations. Reopen the client after changes.

For CLI installs use `npx skills list`, `npx skills check` and `npx skills update macro-micro-planning`. To uninstall, run `npx skills remove macro-micro-planning` and check the selected scope. For manual installs replace or remove only the extracted skill folder after saving local changes. For uploads use the host's skill settings.

Existing planning records remain in the project. Compare templates before adopting upgrades. To retire the workflow, preserve the history and remove only the bounded planning sections from agent instructions after reviewing project dependencies.
