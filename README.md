<div align="center">

<img src="./assets/hero.svg" alt="Rudra Bhungaliya — Systems Engineer & Competitive Programmer" width="100%" />

<br/>

<a href="https://www.linkedin.com/in/rudra-b-5a2441237/"><img src="./assets/icons/linkedin.svg" alt="LinkedIn" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://codeforces.com/profile/metarudra28"><img src="./assets/icons/codeforces.svg" alt="Codeforces" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://leetcode.com/u/metarudra28/"><img src="./assets/icons/leetcode.svg" alt="LeetCode" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://www.codechef.com/users/metarudra28"><img src="./assets/icons/codechef.svg" alt="CodeChef" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://x.com/metarudra28"><img src="./assets/icons/x.svg" alt="X" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="mailto:rud28b@gmail.com"><img src="./assets/icons/email.svg" alt="Email" width="42" /></a>

<br/>

<a href="#projects"><b>Projects</b></a> · <a href="#cp"><b>Competitive Programming</b></a> · <a href="#achievements"><b>Achievements</b></a> · <a href="#stack"><b>Stack</b></a> · <a href="#activity"><b>Activity</b></a>

</div>

---

<a id="projects"></a>

### `// projects · system workflows`

#### [DeployDock](https://github.com/RudraBhungaliya/DeployDock) — Distributed Deployment Platform
`Go` · `TypeScript` · `Apache Kafka` · `ECS Fargate` · `AWS Lambda` · `MongoDB` · `Redis` · `Caddy`

<img src="./assets/workflows/deploydock.svg" alt="DeployDock architecture: GitHub push -> API + Outbox -> Kafka -> Worker -> ECS Fargate Go Builder -> S3/Lambda Web Functions, with Redis Socket.IO logs and Cloudflare/Caddy TLS" width="100%" />

- **Event-driven build pipeline:** GitHub webhooks enqueue deployments via a durable MongoDB outbox to **Kafka**; idempotent workers launch ephemeral **Go ECS Fargate** build containers with bounded concurrency.
- **Serverless serving & live telemetry:** Ships static sites to private **S3** and SSR/Node servers to **ARM64 Lambda Web Functions** behind **Cloudflare + Caddy** wildcard TLS and **SigV4** proxying, streaming logs via **Redis Pub/Sub → Socket.IO** while preserving the last healthy release on failed builds.

---

#### [JobPilot](https://github.com/RudraBhungaliya/JobPilot) — AI-Powered Job Discovery & Application Automation
`Next.js 16` · `TypeScript` · `Express 5` · `PostgreSQL` · `Prisma` · `LangGraph` · `Playwright` · `Redis`

<img src="./assets/workflows/jobpilot.svg" alt="JobPilot workflow: Next.js cockpit -> LangGraph discovery & ranking -> token-bucket queue -> Stealth Playwright/API adapters -> HITL checkpoint or verified ATS receipt" width="100%" />

- **Autonomous LangGraph orchestration:** Runs job discovery, profile-based ranking, deduplication, and tailored application generation through persistent task queues with retries and per-domain token-bucket rate limiting.
- **Playwright + HITL checkpoints:** Automates form submission and resume uploads via **Playwright** and API adapters, pausing at `/checkpoint/:id` for human verification (CAPTCHAs/2FA) and streaming live progress over **SSE** backed by **PostgreSQL**.

---

#### [TED](https://github.com/RudraBhungaliya/Ted) — Real-Time AI Meeting Copilot & Context Engine
`Next.js 16` · `TypeScript` · `Fastify` · `PostgreSQL` · `Prisma` · `Redis` · `Deepgram` · `Electron`

<img src="./assets/workflows/ted.svg" alt="TED realtime pipeline: Electron overlay + OCR -> Fastify WS gateway -> Redis Pub/Sub -> FastAPI Deepgram multi-channel STT & streaming LLM" width="100%" />

- **Multi-channel streaming pipeline:** Captures mic and system audio independently in **Electron**, streaming PCM frames to **Deepgram** for real-time transcription and token-level AI responses without leaving the active workspace.
- **Control plane & overlay:** **Fastify** backed by **PostgreSQL (Prisma)** and **Redis** manages session replay, analytics, and **Razorpay** usage quotas, paired with a click-through **Tesseract OCR** desktop overlay.

---

#### [Chirp](https://github.com/RudraBhungaliya/Chirp) — Real-Time Messaging & Media Transport Engine
`React 19` · `Node.js` · `Express` · `Socket.IO` · `MongoDB` · `Tailwind CSS`

<img src="./assets/workflows/chirp.svg" alt="Chirp architecture: React 19 client -> Socket.IO Gateway & Express REST -> MongoDB persistence with 350 MB media & 24h TTL" width="100%" />

- **Low-latency state sync:** Bidirectional **Socket.IO** messaging with live presence, read receipts, optimistic UI updates, and event deduplication over JWT-authenticated handshakes.
- **Persistent media pipeline:** Supports text, image, audio, and up to **350 MB** video uploads backed by **MongoDB** with automated **24-hour video expiry**.

---

<a id="cp"></a>

### `// competitive programming`

<img src="./assets/cp-telemetry.svg" alt="Competitive programming telemetry: Codeforces Expert 1666, LeetCode Guardian 2138 (Top 1.3%), CodeChef 4-Star 1910, 1500+ solved, ICPC & Meta Hacker Cup" width="100%" />

---

<a id="achievements"></a>

### `// achievements & profile`

<img src="./assets/impact-radar.svg" alt="Achievements: WorldQuant Gold Level Global Rank 1500, ICPC & Meta Hacker Cup, PDEU B.Tech Computer Engineering CGPA 8.48/10, and capability radar" width="100%" />

---

<a id="stack"></a>

### `// tech stack`

<img src="./assets/stack.svg" alt="Technical stack: C++, TypeScript, JavaScript, C, Go, Python, Node.js, Express, Fastify, Next.js, React.js, Electron, FastAPI, PostgreSQL, MongoDB, MySQL, Redis, Kafka, Prisma, AWS, Docker, LangGraph, Playwright, Socket.IO, Caddy, CI/CD" width="100%" />

---

<a id="activity"></a>

### `// contribution pulse`

<div align="center">
  <img src="https://raw.githubusercontent.com/RudraBhungaliya/RudraBhungaliya/output/snake-dark.svg" alt="GitHub contribution snake" width="100%" />
</div>
