# Macro Micro Planning

**Pick up a project in a fresh chat, even when you switch assistants.** This [Agent Skill](https://agentskills.io/specification) keeps milestones, work in progress, review evidence and the next action in versionable Markdown files inside your project.

[Install by platform](docs/install.md) · [Download skill ZIP](https://github.com/Tanjim-Noor/Macro-Micro-Planning/releases/latest/download/macro-micro-planning.zip) · [Try a walkthrough](docs/walkthrough.md) · [Inspect SKILL.md](skills/macro-micro-planning/SKILL.md) · [MIT](LICENSE)

## Quick start

From the project where you want to use the skill, run this with Node.js and npm installed. Choose the assistant in the installer if prompted.

```sh
npx skills add Tanjim-Noor/Macro-Micro-Planning --skill macro-micro-planning
```

For a particular client, append `-a codex`, `-a claude-code`, `-a grok` or another [agent ID](docs/agents.md). Add `-g` for a personal installation where supported. **ChatGPT or Claude web users** can go straight to the [upload guide](docs/install.md#chat-apps).

Open a fresh session in the target project and ask:

> Use macro-micro-planning to inspect this project. Preserve existing plans and map unfinished work to milestones. Set up the planning files, draft the first micro plan and show me where to resume. Stop before implementation.

Installing makes the skill available. The prompt above asks the assistant to create project records. For a read-only first look, ask for an audit without edits.

## Read the first paragraph to catch up

Every plan, review and handoff now opens with the story of the work. A plan explains what needs to change and why. Once the work is finished, its opening describes what actually changed. The tracking fields, evidence tables and links stay below it.

**Before** · A review that requires the reader to look up two tasks

> API1-02 in review. Edge-case validation incomplete. UI1-01 dependency outstanding.

**After** · The same review explains what the team can do next

> Clearing the search box now returns an empty list, but typing a space still displays every product. Ordinary searches passed their tests. The interface team needs both kinds of blank input to behave alike before it can connect the search box. The service owner can fix this by trimming spaces before checking the query and then rerunning all three tests.

See the [software and research examples](skills/macro-micro-planning/references/writing.md#examples) or [upgrade an existing project](docs/install.md#upgrade-project-templates).

## What survives a change of session?

Imagine a team adding catalogue search. The backend developer has finished the index, the interface is underway and one edge case still fails. A new contributor can trace what happened without reconstructing a conversation.

```mermaid
flowchart LR
    A["Week 1 · Agree on search results"] --> B["API track · Build index"]
    A --> C["UI track · Draft search page"]
    B --> D{"Review fixtures"}
    D -->|Empty query fails| E["Record failure and fix"]
    E --> D
    D -->|Pass| F["Handoff · API response and tests"]
    C --> G["Week 2 · Connect search page"]
    F --> G
    G --> H["Week 6 · New chat reads next action"]
    style F fill:#d1fae5,stroke:#047857,color:#064e3b
    style H fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
```

| A returning contributor asks | Where to look | Example answer |
| --- | --- | --- |
| What are we delivering? | Track macro | Search by product name |
| What is in progress? | Current micro plan | Connect the results page |
| What passed? | Matching review | Empty and populated query fixtures |
| Why did we choose this? | Shared decision log | Blank queries must return an empty list |
| Where do I start? | Separate handoff | Verify the response fixture before wiring the UI |

## How a plan closes

```mermaid
flowchart TD
    M["Macro · milestone and acceptance criteria"] --> P["Micro · numbered steps"]
    P --> W["Record evidence and exact next action"]
    W --> R{"Full review passed?"}
    R -->|No| B["Record blocker or corrective step"]
    B --> W
    R -->|Yes| H["Write separate handoff"]
    H --> S["Update plan, macro and project index"]
    S --> N["Resume next agreed task or close track"]
```

A track has one active micro plan. Independent tracks can run together. A phase review covers that phase only. A full pass, linked handoff and updated records are required for completion. A final handoff can state when to reopen the track.

## Files created in your project

```text
planning/
├── README.md                         Current position across tracks
├── workflow.md                       Standalone instructions
├── decisions-log.md                  Dated decisions and their sources
├── macro-plans/track-a-search.md      Milestones and acceptance criteria
├── micro-plans/track-a/A1-01-index.md
├── reviews/track-a/A1-01-index.md
├── handoffs/track-a/A1-01-index.md
├── maintenance/                      Separate work and reviews
└── archive/README.md                 Links to preserved history
```

The assistant can adapt the [templates](skills/macro-micro-planning/assets/templates) to a new or running project. Setup creates or updates `AGENTS.md` and places a bounded workflow section in existing `CLAUDE.md`, `.claude/CLAUDE.md`, `GEMINI.md` and `.github/copilot-instructions.md` files. Review the changes, especially local customisations inside managed sections.

## Safety and verification

The workflow runs as text instructions. Optional [Python helpers](skills/macro-micro-planning/scripts) preview setup, create files and check structural consistency locally. They use the standard library and require no API key. Review scripts and project permissions before use. A passing structural check cannot establish that evidence is truthful or an approval was granted.

[Run setup and tests](docs/walkthrough.md) · [Marketplace discovery](docs/discovery.md) · [Report a problem](https://github.com/Tanjim-Noor/Macro-Micro-Planning/issues)

Contributions are welcome. For a new client, include the version, installation steps and how you verified discovery. Use fictional project data in examples.
