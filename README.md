<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
  <img src="assets/banner-light.svg" alt="Ayush Tikone — AI Engineer, Agentic RAG & Document Intelligence" width="100%" />
</picture>

**AI-ML Engineer at [IRIS RegTech Solutions](https://irisregtech.com)** (Jul 2025 – present) · Mumbai, India.
I own LLM systems end to end: retrieval, grounding, evaluation, latency, and deployment.

**Focus areas**
- 🧭 **Agentic RAG & multi-agent systems:** LangGraph pipelines with human-in-the-loop checkpoints and bounded self-correction.
- 🔎 **Retrieval quality:** hybrid search (dense + BM25 + RRF), reranking, and the evals that decide which of these actually help.
- 📑 **Document intelligence for RegTech:** grounded, auditable answers over regulations and policies, with refusals when a claim can't be cited.

## Featured projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://complianceiq-fln3.onrender.com"><img src="https://raw.githubusercontent.com/Ayush-191203/complianceiq/main/frontend/static/og.png" alt="ComplianceIQ" /></a>

### [ComplianceIQ](https://github.com/Ayush-191203/complianceiq)
An agentic regulatory-gap analyst. It maps **GDPR and RBI IT-governance** obligations to policy clauses, finds gaps and conflicts, and cites both sides verbatim, or abstains.

**82%** status accuracy · **98%** abstention accuracy (6/6 fabricated obligations refused) · **0.96** recall@5 · 0 missed issues on the gold set

`LangGraph` `CRAG` `Qdrant + BM25 + RRF` `NetworkX` `MCP` `Three.js`

**[Live demo](https://complianceiq-fln3.onrender.com)** · [Code & eval](https://github.com/Ayush-191203/complianceiq#evaluation)
</td>
<td width="50%" valign="top">
<a href="https://deepresearch-agent-3qiy.onrender.com"><img src="https://raw.githubusercontent.com/Ayush-191203/deepresearch-agent/main/frontend/static/og.png" alt="DeepResearch Agent" /></a>

### [DeepResearch Agent](https://github.com/Ayush-191203/deepresearch-agent)
A multi-agent research system. It plans, lets you approve the plan, searches in parallel, **verifies every claim against a verbatim quote**, and writes a cited report.

**95%** of cited sentences fully supported by their quotes · **71%** key-point coverage · **$0.013**/run · 20-question eval

`LangGraph` `human-in-the-loop` `SSE streaming` `FastAPI` `SvelteKit`

**[Live demo](https://deepresearch-agent-3qiy.onrender.com)** · [Code & eval](https://github.com/Ayush-191203/deepresearch-agent#evaluation)
</td>
</tr>
</table>

<sub>Personal projects, built on public data and synthetic documents. Every number above comes from an eval in the repo that you can re-run (`make eval`).</sub>

**At work** (described without confidential details): an embeddable multi-tenant RAG chatbot (internal hackathon project, deployed) with hybrid pgvector + Postgres full-text retrieval, RRF, cross-encoder reranking, adaptive-k MMR and a citation-grounded refusal layer. **1.000 recall / 0.938 nDCG** on a 24-case gold set, **−43% LLM context** at equal recall, **7.6× faster** synthesis (28.09 s → 3.70 s), and **7/7** correct answer/refuse decisions.

## How I build

| Principle | In practice |
|---|---|
| **Eval first** | A gold set and a re-runnable `make eval` come before tuning. Ablations decide the pipeline; in ComplianceIQ they removed the reranker, because it measurably hurt. |
| **Cite everything, or refuse** | Findings ship only with verbatim quotes that are checked against the source. If a claim can't be verified, the system abstains instead of guessing. |
| **Cost & latency are features** | Token and tool budgets, cheap models where they suffice, caching, and latency measured per step. |
| **Ship it** | Typed Python, tests that run without API keys, CI, Docker, a live demo, and a README that states its limitations. |

## Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Qdrant](https://img.shields.io/badge/Qdrant-DC244C?style=flat-square)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL%20%2B%20pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![FAISS](https://img.shields.io/badge/FAISS-0467DF?style=flat-square)
![SvelteKit](https://img.shields.io/badge/SvelteKit-FF3E00?style=flat-square&logo=svelte&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)

## Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-ayushtikone19-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ayushtikone19)
[![Email](https://img.shields.io/badge/Email-tikoneayush%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:tikoneayush@gmail.com)

Open to conversations about AI engineering roles: agentic systems, RAG, and LLM evaluation.

<details>
<summary>GitHub stats</summary>
<br />

<img src="https://github-readme-stats.vercel.app/api?username=Ayush-191203&show_icons=true&hide_border=true&theme=transparent&include_all_commits=true&count_private=true" alt="GitHub stats" height="165" />
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Ayush-191203&layout=compact&hide_border=true&theme=transparent&exclude_repo=api-task" alt="Top languages" height="165" />
</details>
