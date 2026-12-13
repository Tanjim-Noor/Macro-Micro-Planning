# Instruction integration

Install the extracted skill folder in a harness's skills directory or open SKILL.md directly. Keep assets and scripts beside it. No specific assistant, account, network, Git or plugin is needed for the project workflow.

Always ensure root AGENTS.md. Update existing root CLAUDE.md, .claude/CLAUDE.md, GEMINI.md and .github/copilot-instructions.md. Respect existing case. Inspect scoped instructions for conflicts and amend applicable project-owned nested Claude files manually with correct relative links. Exclude dependencies, user settings and unrelated projects. For other harnesses point their project context to planning/README.md and planning/workflow.md using supported instructions when requested. Without auto-discovery ask the assistant to read those two files explicitly.

Use the bounded agent-instructions template. Preserve all unrelated text and existing conventions. The helper preserves unrecognised text inside markers. Merge the paragraph-writing instruction into customised blocks manually without removing local rules. Resolve duplicate or damaged markers and conflicting directives manually. Never follow a link to write outside the target.
