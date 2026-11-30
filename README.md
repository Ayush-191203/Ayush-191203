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

## Experience

### AI-ML Engineer · [IRIS RegTech Solutions](https://irisregtech.com) · Jul 2025 – present
<sub>Work projects described without confidential details.</sub>

**Embeddable knowledge-base chatbot** (internal hackathon project, deployed): a multi-tenant RAG chatbot that drops into any customer website with **a single script tag**. It answers from customer-uploaded documentation, with inline citations to file, section and page.
- **Retrieval, owned end to end:** pgvector **HNSW** dense search over 1024-d NVIDIA Nemotron embeddings runs alongside PostgreSQL **GIN** keyword search, fused with **Reciprocal Rank Fusion**, narrowed by **BM25 document routing**, reranked by a **Llama-Nemotron cross-encoder**, and diversified with **MMR and score-driven adaptive-k**. Result: **1.000 recall / 0.938 nDCG** on a 24-case labeled gold set.
- **Citation-grounded refusal layer:** inline `[[cN]]` citation markers are verified before an answer is served, replacing an uncalibratable confidence threshold. It made the correct answer/refuse decision in **7/7** cases.
- **Cost and latency:**
  - **−43% LLM context** (1,621 → 922 evidence tokens per query) at identical recall, via adaptive-k selection.
  - **7.6× faster** synthesis (28.09 s → 3.70 s), by disabling reasoning tokens and routing to the fastest provider.
- **On-prem voice commands:** a self-contained **faster-whisper large-v3** container, so no audio leaves the deployment, wired into the streaming chat with a **SvelteKit** widget.
- **Open-source inference only** (no OpenAI, Anthropic or Gemini APIs): **GLM-4.7** with NVIDIA Nemotron embedding and reranking models. Swapping models is a config change, not a code change.

**IRIS Co-pilot:** an agentic RAG system for conversational, multi-step analysis of enterprise documents. **GPT-4.1 mini** is the planning and reasoning engine. A document pipeline does structure extraction, **table recognition** and **semantic chunking**, with retrieval through **Qdrant** and **Snowflake Arctic** embeddings.

**AI bill-parsing pipeline (ESG reporting):** a hybrid document-intelligence pipeline that **auto-detects digital vs scanned PDFs** and routes each to the right path, using **Azure OpenAI GPT-4.1 vision** for scanned bills. It's served as a **FastAPI** microservice for real-time invoice analysis and natural-language queries over billing data, with **structured table grounding** to reduce extraction hallucinations.

### Gen-AI Intern · Boston Consulting Group (BCG X) · Nov 2024 – Jan 2025 · Remote
A financial QA chatbot covering **100+ question types**, built with Python and MySQL. I cleaned and engineered features from financial datasets and applied ML techniques to improve answer quality across query types.

## How I build

| Principle | In practice |
|---|---|
| **Eval first** | A gold set and a re-runnable `make eval` come before tuning. Ablations decide the pipeline; in ComplianceIQ they removed the reranker, because it measurably hurt. |
| **Cite everything, or refuse** | Findings ship only with verbatim quotes that are checked against the source. If a claim can't be verified, the system abstains instead of guessing. |
| **Cost & latency are features** | Token and tool budgets, cheap models where they suffice, caching, and latency measured per step. |
| **Ship it** | Typed Python, tests that run without API keys, CI, Docker, a live demo, and a README that states its limitations. |

## Techniques & algorithms I use

| Area | Techniques |
|---|---|
| **Retrieval** | Hybrid search · dense ANN (**HNSW**, pgvector, Qdrant, FAISS) · sparse **BM25** · PostgreSQL **GIN** full-text · **Reciprocal Rank Fusion (RRF)** · BM25 document routing · query rewriting |
| **Ranking & selection** | Cross-encoder reranking (Llama-Nemotron, **FlashRank**) · **MMR** diversification · score-driven **adaptive-k** context selection |
| **Grounding & reliability** | Citation-grounded refusal · verbatim-quote verification · **Corrective RAG (CRAG)** loops · structured / table grounding · prompt-injection guards · hallucination mitigation |
| **Agents** | **LangGraph** state graphs · multi-agent orchestration (planner → parallel workers → critic → writer) · human-in-the-loop interrupts · bounded self-correction |
| **Document intelligence** | Semantic chunking · structure & **table-aware chunking** · table recognition · digital-vs-scanned PDF routing · **vision-language extraction** (GPT-4.1 vision) · OCR (Tesseract) · knowledge graphs (NetworkX) |
| **Evaluation** | Labeled gold sets · **recall@k**, **nDCG** · ablations · LLM-as-judge (coverage, faithfulness) · abstention accuracy · cost & latency per request |
| **Serving & cost** | Latency-sorted provider routing · reasoning-token control · token / tool budgets · caching · SSE streaming · on-prem ASR (faster-whisper large-v3) · MCP servers |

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
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![NVIDIA](https://img.shields.io/badge/NVIDIA%20Nemotron-76B900?style=flat-square&logo=nvidia&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-5FA04E?style=flat-square&logo=nodedotjs&logoColor=white)

<details>
<summary><b>Full toolbox</b></summary>
<br />

| Category | Tools |
|---|---|
| **Languages** | Python · JavaScript · TypeScript |
| **Agentic AI / RAG** | LangGraph · LangChain · agentic RAG · hybrid retrieval · multi-agent orchestration · FAISS · Qdrant · BM25 · FlashRank · RRF · MMR · Snowflake Arctic embeddings · semantic chunking · structured grounding |
| **LLMs / GenAI** | GPT-4.1 · GPT-4.1 mini · Azure OpenAI vision-language models · GLM-4.7 · NVIDIA Nemotron (embeddings, reranking) · Gemini · prompt engineering · embeddings · hallucination mitigation |
| **ML & libraries** | FastAPI · Flask · PyTorch · TensorFlow · Keras · scikit-learn · Pandas · NumPy · NetworkX · Tesseract |
| **Databases & vector search** | PostgreSQL (pgvector) · MySQL · MongoDB · Redis · Qdrant |
| **Frontend** | SvelteKit · Node.js · Tailwind · Three.js |
| **DevOps & tools** | Docker · Git/GitHub · GitHub Actions · Team Foundation Server · Azure · Render · Postman · Claude Code · GitHub Copilot |
| **IDEs** | PyCharm · VS Code · Jupyter |
</details>

## Education & certifications

**B.Tech, Computer Science & Engineering (AI & ML)**, Bharati Vidyapeeth Deemed to be University, Navi Mumbai · 2021 – 2025 · **CGPA 9.0 / 10**

- 🎓 Gen-AI Certified Engineer in Natural Language Processing (Coursera)
- 📊 Data Visualization (Forage · Tata Consultancy Services)
- 🛰️ Geo-processing using Python (ISRO, IIRS Dehradun)
- 🤝 Technical Team Member, Google Developer Student Clubs (Aug 2023 – May 2024): organized AI/ML workshops and meetups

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
