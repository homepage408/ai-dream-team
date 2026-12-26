# Dream Team

Six skills that can be used together or individually. Each folder stands alone, so you can copy only the ones you need.

| Skill | Used for |
|---|---|
| `tech-oracle` | Technology questions, discussing business ideas, choosing a stack, testing whether an idea is needed |
| `plan-commander` | Writing a plan, waiting for approval, then executing |
| `backend-guardian` | APIs, databases, authentication, data security, finding the cause of server bugs |
| `frontend-crafter` | Turning designs into code, components, performance, frontend security |
| `design-maestro` | Web, mobile, and logo design, design reviews |
| `bug-hunter` | Testing a finished application: business flows and their holes |

Each skill first identifies the project's stack and versions, then reads the matching guide. Technology that is not listed is handled with a set of questions and its official documentation.

## Use with Claude

### Claude Code

1. Install from this folder:

   ```bash
   mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/
   ```

2. Start `claude` in your project folder. If it was already running, restart it.
3. Type `/` followed by the skill name, or just describe the task and let Claude choose:

   ```
   /tech-oracle I run a laundry business with 3 branches and receipts keep getting lost. what should I build?
   /plan-commander pickup and delivery feature with online payment
   ok, go ahead and execute
   /bug-hunter check the flow from order to payment on localhost:3000
   ```

### Claude app (web and desktop)

1. In **Settings > Capabilities**, turn on **Code execution and file creation**.
2. In **Customize > Skills**, upload the `.skill` files you want from `individual/`, one at a time.
3. Name the skill in your message: "Use the tech-oracle skill. Laravel or Go for a cashier app?"

The app cannot reach your computer's `localhost`, so use Claude Code for `bug-hunter` and project code.

## Use with Gemini

### Gemini CLI

1. Install from this folder:

   ```bash
   mkdir -p ~/.agents/skills && cp -r skills/* ~/.agents/skills/
   ```

2. Check that all six appear: `gemini skills list`
3. Start `gemini` in your project folder and name the skill in your request:

   ```
   Use the backend-guardian skill to review the security of the payment endpoint
   ```

4. Approve the prompt that asks to activate the skill.

### Antigravity

1. Install from this folder. This location works for the App, CLI, and IDE:

   ```bash
   mkdir -p ~/.gemini/config/skills && cp -r skills/* ~/.gemini/config/skills/
   ```

2. In the App or CLI (`agy`), type `/` followed by the skill name. In the IDE, name the skill in your request.

   ```
   /design-maestro logo for "Morning Soap" laundry, no bubbles please
   /frontend-crafter turn this design into code, mobile and desktop
   ```

## Tips

- Full flow: `tech-oracle`, `plan-commander`, **your approval**, `design-maestro`, `backend-guardian` and `frontend-crafter`, `bug-hunter`. For a small fix, go straight to the matching skill.
- The skills answer in whatever language you write in.
- After changing a skill, run the install commands again for every tool you use.

For single-project installs, more commands, and troubleshooting, see [USAGE.md](USAGE.md).

Panduan memakai semua skill dalam bahasa Indonesia: [PANDUAN-SKILL.md](PANDUAN-SKILL.md).

## Maintaining

Security, privacy, and technology references were checked in December 2026. Review them about every 6 months, especially:
- `backend-guardian/references/security.md`
- `backend-guardian/references/privacy.md`
- `frontend-crafter/references/security.md`
- `tech-oracle/references/stack-guide.md`
- `tech-oracle/references/tech-landscape.md`
- `backend-guardian/references/stacks.md`
- `frontend-crafter/references/stacks.md`
- `design-maestro/references/platforms.md`
- `backend-guardian/references/postgres.md`

## Inspired by

Ideas were compared with these public skill collections and written in our own words. Stars were read from GitHub on 26 December 2026.

| Collection | Stars | Influence |
|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | 358k | Repeatable bug signals, facts versus decisions, wide changes in steps, tests worth keeping |
| [obra/superpowers](https://github.com/obra/superpowers) | 344k | Evidence before claims, root cause first, plans others can follow |
| [anthropics/skills](https://github.com/anthropics/skills) | 212k | Design direction checked before building, look first in browser tests |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 172k | Read for comparison |
| [garrytan/gstack](https://github.com/garrytan/gstack) | 146k | Evidence of demand |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 131k | Purpose per screen, critique, improve versus redesign |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 127k | Trust boundaries, API contracts, observability, trying to disprove decisions |
| [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) | not checked | Overall skill structure |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 36k | Frontend performance priorities |
| [trailofbits/skills](https://github.com/trailofbits/skills) | 9k | Ruling out false findings |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | 3k | PostgreSQL topics |

## License

[MIT](LICENSE)
