<div align="center">

<img src="./assets/hero.svg" alt="Rudra Bhungaliya — Distributed Systems, Realtime AI & Competitive Programming" width="100%" />

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-RudraBhungaliya-0e1525?style=for-the-badge&logo=github&logoColor=38bdf8)](https://github.com/RudraBhungaliya)
[![Codeforces](https://img.shields.io/badge/Codeforces-Expert_1666-0e1525?style=for-the-badge&logo=codeforces&logoColor=38bdf8)](https://codeforces.com/profile/metarudra28)
[![LeetCode](https://img.shields.io/badge/LeetCode-2058_(Top_1.94%25)-0e1525?style=for-the-badge&logo=leetcode&logoColor=fbbf24)](https://leetcode.com/u/metarudra28/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Rudra_B-0e1525?style=for-the-badge&logo=linkedin&logoColor=38bdf8)](https://www.linkedin.com/in/rudra-b-5a2441237/)
[![X](https://img.shields.io/badge/X-@metarudra28-0e1525?style=for-the-badge&logo=x&logoColor=e2e8f0)](https://x.com/metarudra28)
[![Instagram](https://img.shields.io/badge/Instagram-rudrabhungaliya-0e1525?style=for-the-badge&logo=instagram&logoColor=fb7185)](https://www.instagram.com/rudrabhungaliya)

<br/>

<a href="#workflows"><b>Workflows</b></a> · <a href="#cp"><b>Competitive Programming</b></a> · <a href="#builds"><b>Builds &amp; Contributions</b></a> · <a href="#stack"><b>Stack</b></a> · <a href="#activity"><b>Activity</b></a>

</div>

---

<a id="workflows"></a>

### `// system workflows`

#### [DeployDock](https://github.com/RudraBhungaliya/DeployDock) · `Go · TypeScript · Kafka · ECS Fargate · AWS Lambda · Caddy`

<img src="./assets/workflows/deploydock.svg" alt="DeployDock architecture: GitHub push -> API + Outbox -> Kafka -> Worker -> ECS Fargate Go Builder -> S3/Lambda, with Redis Socket.IO logs and Caddy TLS reverse proxy" width="100%" />

- **Durable build orchestration:** MongoDB outbox publishes verified GitHub push events to Kafka; an idempotent worker dispatches ephemeral Go build containers on **AWS ECS Fargate** (capped concurrency with retry safety).
- **Zero-downtime edge & streaming:** Static builds ship to private **S3** and SSR/API workloads package into **ARM64 Lambda Web Functions**, fronted by **Cloudflare + Caddy** wildcard TLS (`*.deploydock.dev`) and **SigV4** proxying, with live **Redis Pub/Sub → Socket.IO** build logs.

---

#### [JobPilot](https://github.com/RudraBhungaliya/JobPilot) · `Next.js 16 · Express 5 · LangGraph · Playwright · PostgreSQL`

<img src="./assets/workflows/jobpilot.svg" alt="JobPilot workflow: ATS discovery -> LangGraph ranking and tailoring -> API/Playwright execution pool -> HITL checkpoint or verified receipt" width="100%" />

- **State-driven automation & HITL:** Runs a cyclical **LangGraph** pipeline (`FetchNode`, cosine ranking, tailoring) backed by API adapters and a stealth **Playwright** browser pool, pausing cleanly at `/checkpoint/:id` when CAPTCHAs or 2FA appear (`#18`, `#22`).
- **Strict correctness invariants:** Enforces evidence-backed `SUBMITTED` state transitions, canonical URL deduplication, and trustworthy dashboard metrics (`#19`, `#20`, `#21`).

---

#### [Ted](https://github.com/RudraBhungaliya/Ted) · `Electron · Fastify · FastAPI · Redis Pub/Sub · Deepgram · Prisma`

<img src="./assets/workflows/ted.svg" alt="Ted realtime pipeline: Electron overlay -> Fastify WebSocket gateway -> Redis Pub/Sub -> FastAPI Deepgram STT and Gemini/Grok streaming" width="100%" />

- **Low-latency split runtime:** Decouples the **Fastify** WebSocket control plane (`:4000`) from a stateless **FastAPI** AI runtime (`:8000`) over **Redis Pub/Sub**, streaming PCM audio and screen OCR to Deepgram `nova-2` and Gemini/Grok (`#3`–`#7`, `#9`, `#10`).
- **Session & quota enforcement:** **Prisma + PostgreSQL** tracks transcripts, session replay state, and **Razorpay** subscription quotas (`#8`, `#11`).

---

#### [Chirp](https://github.com/RudraBhungaliya/Chirp) &amp; [Edusolve](https://github.com/aryan-65548/Edusolve) · `Socket.IO · MongoDB · Python`

<img src="./assets/workflows/chirp-edusolve.svg" alt="Chirp real-time chat architecture and Edusolve modular AI tutor refactor" width="100%" />

- **[Chirp](https://github.com/RudraBhungaliya/Chirp):** Real-time messaging app (`React 19`, `Socket.IO`, `MongoDB`) with Google OAuth2 + JWT socket handshakes, optimistic message UI, presence/idle tracking, and soft-deletes.
- **[Edusolve](https://github.com/aryan-65548/Edusolve):** Refactored coupled tutor handlers into a modular AI tutor core service ([PR #2](https://github.com/aryan-65548/Edusolve/pull/2)) and documented local setup ([PR #1](https://github.com/aryan-65548/Edusolve/pull/1)).

---

<a id="cp"></a>

### `// competitive programming`

<img src="./assets/cp-telemetry.svg" alt="Codeforces Expert 1666 across 62 contests (1260 solved) and LeetCode 2058 rating Top 1.94% (292 solved)" width="100%" />

---

<a id="builds"></a>

### `// other builds`

<details>
<summary><b>More repositories — quant research, real-time editor, utilities</b></summary>

| Repository | Stack | What it is |
|:---|:---|:---|
| [Alphas](https://github.com/RudraBhungaliya/Alphas) | `Python` | International Quant Championship 2025 (Stage 1) alpha generation models & experiments |
| [CodeColab](https://github.com/RudraBhungaliya/CodeColab) | `JavaScript` | Collaborative real-time coding workspace |
| [BlogPort](https://github.com/RudraBhungaliya/BlogPort) | `JavaScript` | Full-stack publishing & blogging platform |
| [ApeType](https://github.com/RudraBhungaliya/ApeType) | `JavaScript` | Minimalist typing speed trainer |
| [Pokedex-Kanto](https://github.com/RudraBhungaliya/Pokedex-Kanto) | `React · TypeScript` | Interactive Kanto Pokédex powered by PokéAPI |

</details>

---

<a id="stack"></a>

### `// tech stack`

<img src="./assets/stack.svg" alt="Tech stack: TypeScript, JavaScript, C++, Go, Python, Node.js, Express, Fastify, FastAPI, Socket.IO, Prisma, AWS ECS/Lambda/S3, Docker, Kafka, Caddy, Cloudflare, GitHub Actions, PostgreSQL, MongoDB, Redis, MySQL, LangGraph, Playwright, React, Next.js, Tailwind CSS, Electron" width="100%" />

---

<a id="activity"></a>

### `// contribution pulse`

<div align="center">
  <img src="https://raw.githubusercontent.com/RudraBhungaliya/RudraBhungaliya/output/snake-dark.svg" alt="GitHub contribution snake" width="100%" />
</div>

---

<div align="center">

**[GitHub](https://github.com/RudraBhungaliya) · [Codeforces](https://codeforces.com/profile/metarudra28) · [LeetCode](https://leetcode.com/u/metarudra28/) · [LinkedIn](https://www.linkedin.com/in/rudra-b-5a2441237/) · [X](https://x.com/metarudra28) · [Instagram](https://www.instagram.com/rudrabhungaliya)**

</div>
