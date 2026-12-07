# System Design Coach

**Learn system design by building — instead of blindly clicking Accept.**

An [Agent Skill](https://agentskills.io) that turns the 40 animated, interactive lessons at [designed-to-scale.vercel.app](https://designed-to-scale.vercel.app/) into a live architectural mentor inside **Claude Code**, **Cursor**, **Codex**, **Antigravity**, **Windsurf**, and any Agent Skills-compatible coding agent.

Instead of letting your AI agent silently pick your database, caching layer, queue, or rate limiter, it **pauses before writing architecture code**, sends you the exact 2-minute interactive visual lesson in your language, compares concrete options for your project's scale, and waits for **you** to decide.

---

## Installation

Install with one command using the [skills CLI](https://skills.sh):

```bash
npx skills add tamtom/system-design-coach
```

### Updating

```bash
npx skills check
npx skills update
```

### Manual install (any Agent Skills tool)

Copy `skills/system-design-coach/` into your agent's skills directory:

- **Claude Code:** `~/.claude/skills/system-design-coach/` (global) or `.claude/skills/system-design-coach/` (project)
- **Codex:** `~/.codex/skills/system-design-coach/`
- **Cursor:** `.cursor/skills/system-design-coach/`
- **Universal / Antigravity:** `.agents/skills/system-design-coach/`

---

## How it works

1. **You build normally.** UI edits, styling, copy changes, and simple bug fixes run with zero friction.
2. **Your agent hits a real system design fork** (e.g. `Caching`, `Rate Limiting`, `SQL vs NoSQL`, `Message Queues`, `WebSockets`, `Auth`, `File Uploads`).
3. **It pauses with a compact checkpoint:**
   - Plain 1–2 sentence explanation tied to *your* project
   - Direct link to the matching animated lesson on `designed-to-scale.vercel.app`
   - 2–3 concrete options with real trade-offs + a pragmatic recommendation for your current stage
4. **You decide, then it builds.** Want to skip on a specific task? Just say `"just build it"` or `"كمّل لحالك"`.

---

## Auto-language matching (21 languages)

The skill automatically matches the language you talk to your agent in:

- **English chat** → responds in English and links `https://designed-to-scale.vercel.app/#/<lesson>/1`
- **Arabic chat** → responds in Arabic and links `https://designed-to-scale.vercel.app/?lang=ar#/<lesson>/1` (full RTL)
- **19 more supported languages** (`es`, `pt`, `fr`, `it`, `de`, `nl`, `pl`, `tr`, `id`, `vi`, `el`, `uk`, `ru`, `zh-Hans`, `zh-Hant`, `ja`, `ko`, `hi`, `he`) → links `?lang=<code>#/<lesson>/1` automatically.

### Example (Plain Vibe Coder prompt — no engineering jargon needed)

> **User:** My products page gets super slow whenever lots of people visit at once. Make it load fast.
>
> **Agent (`system-design-coach`):**
> ### System Design Checkpoint: Caching
> **Why I paused:** Right now every visitor hits your database for the same product list. Adding a cache fixes that, but how you cache changes whether users see stale prices and whether it works across multiple servers.
> **Interactive visual lesson (~2 min):** [Caching](https://designed-to-scale.vercel.app/#/caching/1)
> **Options for your project:**
> 1. **In-memory cache (short TTL):** Zero extra services — **Best when:** single server MVP | **Trade-off:** resets on restart and isn't shared across servers.
> 2. **Redis cache-aside:** Shared across every server — **Best when:** multiple instances or strict cache invalidation | **Trade-off:** adds Redis hosting and invalidation logic.
> **My lean right now:** Start with option 1 if you're on one server, or Redis if you already run multiple instances.
>
> Which option should we build?

---

## Coverage — 40 Interactive Lessons across 9 Chapters

| Chapter | Topics |
|---|---|
| **01. Foundations** | Request Lifecycle, Latency & Throughput, Napkin Math |
| **02. Scaling** | Vertical vs Horizontal, Load Balancing, Stateless Services, Caching, CDN |
| **03. Data & Storage** | SQL vs NoSQL, Indexes, Storage Engines, Replication, Sharding, Consistent Hashing, Unique IDs, CAP, Consensus, Transactions, Files & Media |
| **04. Communication** | REST / RPC / GraphQL, Message Queues, Pub/Sub, Real-time Updates |
| **05. Reliability** | Redundancy & Failover, Rate Limiting, Timeouts & Retries, Observability |
| **06. Architecture** | Monolith vs Microservices, Service Discovery & Gateways, Sagas, Batch & Stream |
| **07. Security** | Authentication, Authorization, Encryption & Secrets |
| **08. Shipping** | Testing, CI/CD & Deployments |
| **09. Whole Systems** | HLD & LLD, Design a URL Shortener, Design a News Feed, Design a Chat System |

---

## Repository structure

Follows the [Agent Skills open specification](https://agentskills.io) with progressive disclosure so the skill stays lightweight at discovery time:

```text
skills/
└── system-design-coach/
    ├── SKILL.md                  # Core pause protocol, trigger rules & language matching
    └── references/
        ├── lessons.md            # 40 verified lesson slugs across 9 chapters
        └── languages.md          # 21 verified language codes & URL rules
```

## Credits

- **Interactive System Design Course:** [designed-to-scale.vercel.app](https://designed-to-scale.vercel.app/) by **Dilum Sanjaya (`@DilumSanjaya`)**
- **Agent Skill:** Built by **Omar Al-Tamimi (`@tamtom`)**

## License

MIT — see [LICENSE](LICENSE).
