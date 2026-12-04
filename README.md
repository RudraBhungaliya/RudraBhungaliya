<div align="center">

<img src="./assets/hero.svg" alt="Rudra Bhungaliya — Systems, Performance & Algorithms" width="100%" />

<br/>

<a href="https://www.linkedin.com/in/rudra-b-5a2441237/"><img src="./assets/icons/linkedin.svg" alt="LinkedIn" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://codeforces.com/profile/metarudra28"><img src="./assets/icons/codeforces.svg" alt="Codeforces" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://leetcode.com/u/metarudra28/"><img src="./assets/icons/leetcode.svg" alt="LeetCode" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://www.codechef.com/users/metarudra28"><img src="./assets/icons/codechef.svg" alt="CodeChef" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://x.com/metarudra28"><img src="./assets/icons/x.svg" alt="X" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="mailto:rud28b@gmail.com"><img src="./assets/icons/email.svg" alt="Email" width="42" /></a>

<br/>

<a href="#projects"><b>Projects</b></a> · <a href="#competitive-programming"><b>Competitive Programming</b></a> · <a href="#quant"><b>Quantitative Analysis</b></a> · <a href="#stack"><b>Technical Skills</b></a> · <a href="#activity"><b>Activity</b></a>

</div>

---

<a id="projects"></a>

<img src="./assets/headers/projects.svg" alt="01 Projects & System Workflows" width="100%" />

<a href="https://github.com/RudraBhungaliya/DeployDock"><img src="./assets/headers/deploydock-title.svg" alt="DeployDock — Distributed Deployment Platform" width="100%" /></a>

`TypeScript` · `Go` · `Apache Kafka` · `MongoDB` · `Redis` · `Socket.IO` · `Docker` · `Caddy`

<img src="./assets/workflows/deploydock.svg" alt="DeployDock workflow: GitHub webhook -> API + Outbox -> Apache Kafka -> idempotent worker -> Go build runner -> Redis Pub/Sub Socket.IO logs & versioned release proxy" width="100%" />

- Distributed deployment platform for static sites, Next.js applications, and Node.js backends directly from GitHub with automated builds, live streaming logs, and custom HTTPS subdomains.
- Uses a durable **MongoDB** outbox into **Apache Kafka** with idempotent build workers, **Redis Pub/Sub → Socket.IO** log streaming, and atomic release promotion that keeps the previous healthy deployment live if a build fails.

<br/>

<a href="https://github.com/RudraBhungaliya/JobPilot"><img src="./assets/headers/jobpilot-title.svg" alt="JobPilot — AI-Powered Job Discovery & Application Automation" width="100%" /></a>

`Next.js` · `TypeScript` · `Node.js` · `Express.js` · `PostgreSQL` · `Prisma` · `LangGraph` · `Playwright` · `Redis` · `CI/CD`

<img src="./assets/workflows/jobpilot.svg" alt="JobPilot workflow: Next.js cockpit -> LangGraph discovery & ranking -> persistent task queues -> Playwright automation & HITL verification" width="100%" />

- Built a job-discovery pipeline with profile-based ranking, deduplication, and normalized listings across recruitment sources.
- Orchestrated **LangGraph** workflows for resume parsing, candidate-job matching, and tailored application generation.
- Engineered persistent task queues and scheduled workers with bounded concurrency, retries, and recoverable application states, automating forms via **Playwright** with human-in-the-loop verification and **SSE + PostgreSQL** status streaming.

<br/>

<a href="https://github.com/RudraBhungaliya/Ted"><img src="./assets/headers/ted-title.svg" alt="TED — Real-Time AI Meeting Copilot & Context Engine" width="100%" /></a>

`Next.js` · `TypeScript` · `PostgreSQL` · `Prisma` · `Redis` · `Deepgram` · `Electron` · `CI/CD`

<img src="./assets/workflows/ted.svg" alt="TED workflow: Electron overlay + Web Audio + OCR -> TypeScript streaming core & Redis -> Deepgram multi-channel STT & token-level AI delivery" width="100%" />

- Built a real-time AI meeting copilot that captures microphone and system audio, streams speech to **Deepgram** for transcription, and generates context-aware responses via a low-latency multi-channel audio pipeline and **Web Audio APIs**.
- Architectured a **TypeScript** streaming backend backed by **PostgreSQL**, **Prisma**, and **Redis** for session lifecycle management, transcript persistence, analytics, AI conversation history, and subscription-based usage quotas.
- Developed an **Electron** desktop overlay with click-through interaction, OCR-based screen context extraction, and screen capture analysis for incremental token-level assistance.

---

<a id="competitive-programming"></a>

<img src="./assets/headers/cp.svg" alt="02 Competitive Programming" width="100%" />

<img src="./assets/cp-telemetry.svg" alt="Competitive Programming: Codeforces Expert 1666, LeetCode Guardian 2138 (Top 1.3% Globally), CodeChef 4-Star 1910, 1500+ problems solved, ICPC & Meta Hacker Cup" width="100%" />

---

<a id="quant"></a>

<img src="./assets/headers/quant.svg" alt="03 Quantitative Analysis & Telemetry" width="100%" />

<img src="./assets/impact-radar.svg" alt="WorldQuant Challenge Gold Level Global Rank 1500, ICPC & Meta Hacker Cup, and Systems Footprint across DeployDock, TED and JobPilot" width="100%" />

---

<a id="stack"></a>

<img src="./assets/headers/stack.svg" alt="04 Technical Skills" width="100%" />

<img src="./assets/stack.svg" alt="Technical skills: TypeScript, C++, JavaScript, C, Go, Python, Node.js, Express.js, Next.js, React.js, Fastify, Electron, PostgreSQL, MongoDB, MySQL, Redis, LangGraph, Apache Kafka, Playwright, WebSockets, Prisma, Docker, CI/CD, DSA, System Design, OS, DBMS, Computer Networks, OOP" width="100%" />

---

<a id="activity"></a>

<img src="./assets/headers/activity.svg" alt="05 Contribution Pulse" width="100%" />

<div align="center">
  <img src="https://raw.githubusercontent.com/RudraBhungaliya/RudraBhungaliya/output/snake-dark.svg" alt="GitHub contribution snake" width="100%" />
</div>
