<div align="center">

<img src="./assets/hero.svg" alt="Rudra Bhungaliya — Systems, Performance & Algorithms" width="100%" />

<br/>

<a href="https://www.linkedin.com/in/rudra-b-5a2441237/"><img src="./assets/icons/linkedin.svg" alt="LinkedIn" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://codeforces.com/profile/metarudra28"><img src="./assets/icons/codeforces.svg" alt="Codeforces" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://leetcode.com/u/metarudra28/"><img src="./assets/icons/leetcode.svg" alt="LeetCode" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://www.codechef.com/users/metarudra28"><img src="./assets/icons/codechef.svg" alt="CodeChef" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="https://x.com/metarudra28"><img src="./assets/icons/x.svg" alt="X" width="42" /></a>&nbsp;&nbsp;&nbsp;<a href="mailto:rud28b@gmail.com"><img src="./assets/icons/email.svg" alt="Email" width="42" /></a>

<br/>

<a href="#github"><img src="./assets/nav/github.svg" alt="GitHub Activity" /></a>&nbsp;&nbsp;<a href="#projects"><img src="./assets/nav/projects.svg" alt="Projects" /></a>&nbsp;&nbsp;<a href="#competitive-programming"><img src="./assets/nav/cp.svg" alt="Competitive Programming" /></a>&nbsp;&nbsp;<a href="#quant"><img src="./assets/nav/quant.svg" alt="Quantitative" /></a>&nbsp;&nbsp;<a href="#stack"><img src="./assets/nav/skills.svg" alt="Skills" /></a>

<br/>

<img src="https://komarev.com/ghpvc/?username=RudraBhungaliya&label=PROFILE%20VISITS&color=0ea5e9&style=for-the-badge" alt="Profile Visits" />

</div>

---

<a id="github"></a>

<img src="./assets/headers/github.svg" alt="01 GitHub Activity & Streak" width="100%" />

<img src="./assets/github-telemetry.svg" alt="GitHub Activity: Total Contributions, Current Streak, Longest Streak, and 52-Week Pulse" width="100%" />

---

<a id="projects"></a>

<img src="./assets/headers/projects.svg" alt="02 Projects & System Workflows" width="100%" />

<a href="https://github.com/RudraBhungaliya/DeployDock"><img src="./assets/headers/deploydock-title.svg" alt="DeployDock — Automated Deployment Platform" width="100%" /></a>

`Go` · `TypeScript` · `Next.js` · `Express.js` · `Apache Kafka` · `AWS ECS Fargate` · `AWS Lambda` · `AWS S3` · `ECR` · `CloudWatch` · `MongoDB` · `Redis` · `Socket.IO` · `Docker` · `Caddy` · `Cloudflare`

<img src="./assets/workflows/deploydock.svg" alt="DeployDock workflow: GitHub webhook -> API + Outbox -> Apache Kafka -> ECS Worker -> ECS Fargate Go builder -> S3/Lambda Web Functions with Redis Socket.IO logs and Cloudflare/Caddy TLS" width="100%" />

- Automated deployment platform for static sites, Next.js applications, and Node.js backends directly from GitHub with ephemeral **Go** builds on **AWS ECS Fargate**, live streaming logs, and wildcard HTTPS subdomains (`*.deploydock.dev`) via **Cloudflare + Caddy**.
- Uses a durable **MongoDB** outbox into **Apache Kafka** with idempotent workers, **Private S3 + ARM64 Lambda Web Functions** served through a **SigV4** reverse proxy, **Redis Pub/Sub → Socket.IO** log streaming, **CloudWatch** runtime telemetry, and zero-downtime release promotion.

<br/>

<a href="https://github.com/RudraBhungaliya/JobPilot"><img src="./assets/headers/jobpilot-title.svg" alt="JobPilot — AI-Powered Job Discovery & Application Automation" width="100%" /></a>

`Next.js` · `TypeScript` · `Node.js` · `Express.js` · `PostgreSQL` · `Prisma` · `LangGraph` · `Playwright` · `Redis` · `Gemini / OpenAI` · `SSE` · `GitHub Actions`

<img src="./assets/workflows/jobpilot.svg" alt="JobPilot workflow: Next.js cockpit -> LangGraph discovery & ranking -> persistent task queues -> Playwright automation & HITL verification" width="100%" />

- Built a job-discovery pipeline with profile-based ranking, deduplication, and normalized listings across recruitment sources.
- Orchestrated **LangGraph** workflows with **Gemini / OpenAI** for resume parsing, candidate-job matching, and tailored application generation.
- Engineered persistent task queues and scheduled workers with bounded concurrency, retries, and recoverable application states, automating forms via **Playwright** with human-in-the-loop verification and **SSE + PostgreSQL** status streaming.

<br/>

<a href="https://github.com/RudraBhungaliya/Ted"><img src="./assets/headers/ted-title.svg" alt="TED — Real-Time AI Meeting Copilot & Context Engine" width="100%" /></a>

`Next.js` · `TypeScript` · `Fastify` · `Python` · `FastAPI` · `PostgreSQL` · `Prisma` · `Redis` · `Deepgram` · `Gemini / Grok` · `Electron` · `Tesseract OCR` · `Razorpay` · `CI/CD`

<img src="./assets/workflows/ted.svg" alt="TED workflow: Electron overlay + Web Audio + Tesseract OCR -> Fastify control plane & Redis -> FastAPI Deepgram multi-channel STT & Gemini/Grok streaming" width="100%" />

- Built a real-time AI meeting copilot that captures microphone and system audio, streams speech to **Deepgram** in a stateless **Python FastAPI** runtime, and generates context-aware responses via **Gemini / Grok** and **Web Audio APIs**.
- Architectured a **Fastify** control plane backed by **PostgreSQL**, **Prisma**, and **Redis** for session lifecycle management, transcript persistence, analytics, AI conversation history, and **Razorpay** subscription usage quotas.
- Developed an **Electron** desktop overlay with click-through interaction, **Tesseract OCR** screen context extraction, and screen capture analysis for incremental token-level assistance.

---

<a id="competitive-programming"></a>

<img src="./assets/headers/cp.svg" alt="03 Competitive Programming" width="100%" />

<img src="./assets/cp-telemetry.svg" alt="Competitive Programming: Codeforces Expert 1666, LeetCode Guardian 2138 (Top 1.3% Globally), CodeChef 4-Star 1910, 1500+ problems solved, ICPC & Meta Hacker Cup" width="100%" />

---

<a id="quant"></a>

<img src="./assets/headers/quant.svg" alt="04 Quantitative Analysis & Telemetry" width="100%" />

<img src="./assets/impact-radar.svg" alt="WorldQuant Challenge Gold Level Global Rank 1500, ICPC & Meta Hacker Cup, and Systems Footprint across DeployDock, TED and JobPilot" width="100%" />

---

<a id="stack"></a>

<img src="./assets/headers/stack.svg" alt="05 Technical Skills" width="100%" />

<img src="./assets/stack.svg" alt="Technical skills: C++, Go, TypeScript, JavaScript, Python, C, SQL, Bash, Node.js, Express.js, Fastify, FastAPI, Next.js, React, Electron, Tailwind, AWS ECS Fargate, AWS Lambda, S3, ECR, CloudWatch, Docker, Caddy, Cloudflare, PostgreSQL, MongoDB, Redis, MySQL, Apache Kafka, Prisma, LangGraph, Playwright, Socket.IO, WebSockets, SSE, Deepgram, Gemini/OpenAI, GitHub Actions, DSA, System Design, OS, DBMS, Networks, OOP" width="100%" />
