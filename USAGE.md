# Usage guide

How to install and use the Dream Team skills in Claude, Gemini CLI, and Antigravity. Checked December 2026 with Claude Code 2.1.358, Gemini CLI 0.74.1, and Antigravity CLI 1.6.4.

Always copy the whole skill folder, not just `SKILL.md`. The `references/`, `scripts/`, and `assets/` folders are part of the skill.

## Where skills go

| Tool | All projects | One project |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Claude app | Upload the files from `individual/` | - |
| Gemini CLI | `~/.agents/skills/` or `~/.gemini/skills/` | `.agents/skills/` or `.gemini/skills/` |
| Antigravity App and CLI | `~/.agents/skills/` or `~/.gemini/config/skills/` | `.agents/skills/` |
| Antigravity IDE | `~/.gemini/config/skills/` | `.agents/skills/` |

`~/.agents/skills/` covers Gemini CLI, the Antigravity App, and the Antigravity CLI with a single copy.

## Install

Run from this folder (Linux and macOS). Running a command again updates that copy.

```bash
# Claude Code
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/

# Gemini CLI, Antigravity App, Antigravity CLI
mkdir -p ~/.agents/skills && cp -r skills/* ~/.agents/skills/

# Antigravity IDE
mkdir -p ~/.gemini/config/skills && cp -r skills/* ~/.gemini/config/skills/
```

The Antigravity App and CLI also read `~/.gemini/config/skills/`, and it wins over `~/.agents/skills/`. If you use both folders, update both.

## Claude

### Claude Code

1. Start `claude` in your project folder.
2. Type `/` and look for the skill names, or run `/skills`.
3. Call a skill directly, or describe the task and let Claude choose.

```
/plan-commander add a refund feature to the order page
/bug-hunter test checkout on localhost:3000
```

Claude Code picks up skill edits during a session. Restart it if the `skills` folder did not exist when the session started.

### Claude app (web and desktop)

1. In **Settings > Capabilities**, turn on **Code execution and file creation**.
2. Open **Customize > Skills**, click **+**, choose **Create skill**, then **Upload a skill**. If your sidebar shows **Plugins** instead, click **Add**, then **Upload plugin**.
3. Upload one file from `individual/`. A `.skill` file is a ZIP; if it is not accepted, rename a copy to `.zip`.
4. Repeat for each skill you want, and make sure each one is switched on.

Then describe the task, for example: "Use the tech-oracle skill. I run a laundry business with 3 branches, what should I build?"

The app cannot reach your computer's `localhost`. Use Claude Code for `bug-hunter` and for work on project code.

## Gemini CLI

1. Check that the skills are found: `gemini skills list`
2. Start `gemini` in your project folder.
3. Describe the task. Naming the skill makes the choice certain.
4. Approve the prompt that asks to activate the skill.

```
Use the backend-guardian skill to review the security of the payment endpoint
```

| Command inside a session | Purpose |
|---|---|
| `/skills list` | Show the skills found |
| `/skills reload` | Reload after changing files |
| `/skills disable <name>` | Turn a skill off |
| `/skills enable <name>` | Turn it back on |

Project skills load only in folders you have trusted.

## Antigravity

**App**: type `/<skill-name>` in the message box, or describe the task. A skill in use appears as a pill you can click to read it.

**CLI**: run `agy` in the project folder and type `/<skill-name>`. Run `/skills reload` after changing files.

**IDE**: open the **Customizations** menu in the agent side panel to see active skills, then name the skill in your request.

```
/design-maestro redesign the dashboard, most users are on phones
/frontend-crafter build the approved design
```

Remote agents, web, and mobile do not see skills installed only on your computer. Commit them to `.agents/skills/` in the repository, or upload them under **Customizations > Skills**.

## Which skill when

| Step | Skill | Example request |
|---|---|---|
| 1. Decide | `tech-oracle` | "Flutter or React Native for a delivery app?" |
| 2. Plan | `plan-commander` | "Plan the driver tracking feature" |
| 3. Approve | you | "The plan looks good, go ahead" |
| 4. Design | `design-maestro` | "Design the tracking screen" |
| 5. Build | `backend-guardian`, `frontend-crafter` | "Build the location API", "Build the tracking screen" |
| 6. Test | `bug-hunter` | "Is this ready for users?" |

You do not need every step. For a small fix, go straight to the matching skill.

Tips:
- Write in any language; the skills reply in yours.
- State the goal and the limits: who uses it, deadline, budget, what must not change.
- `plan-commander` writes no code until you approve the plan.
- Let `bug-hunter` test locally or on staging, not in production.

## Troubleshooting

| Problem | Try |
|---|---|
| Skill does not appear | The path must be `<skills folder>/<skill-name>/SKILL.md`, with no extra folder in between. Then reload or restart |
| Skill is not chosen automatically | Name it in the request, or use `/<skill-name>` where supported |
| Old version still used | Update every copy listed under Install; upload the file again in the Claude app |
| Skill appears twice | It is installed both for all projects and in this project. Remove one |
| `python3` not found | Needed only for the scripts in `bug-hunter` and `design-maestro`. Install Python 3 |

Official documentation: [Claude Code](https://code.claude.com/docs/en/skills), [Claude app](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [Gemini CLI](https://geminicli.com/docs/cli/skills/), [Antigravity](https://antigravity.google/docs/skills)
