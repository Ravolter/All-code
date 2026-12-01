# Agentic AI self-study plan: from beginner to a deployed KPI diagnostics agent

**Built:** 1 December 2026. Links were checked on this date (see "How the links were checked" at the end).
**Companion file:** [agentic-ai-courses.md](agentic-ai-courses.md) (paid options if the Week 8 checkpoint says to switch).

## Assumptions

These defaults were not specified in the brief. Change any that don't fit.

1. **Length: 16 weeks.** 15 teaching weeks plus 1 catch-up and capstone week (Week 16), then 2 NVIDIA exam-prep weeks (17–18). Sixteen is enough to cover all seven stages, with 2–3 weeks on each hard stage (evaluation, agents, orchestration), within 8–10 h a week.
2. **Model provider: the Claude API**, since you already use Claude. Develop with **Claude Haiku 5.5** (cheapest) and run final evaluations with **Claude Sonnet 5.5**. Prices are under "API budget".
3. **Embeddings are free and local** (sentence-transformers), because the Claude API has no embeddings endpoint and this keeps RAG at €0.
4. **Main dataset: synthetic data you generate yourself** with deliberately planted anomalies, such as a conversion drop in one category and one country. You know the true cause of every anomaly, so accuracy can be measured exactly. The public Olist e-commerce dataset is an optional real-data test in Week 16.
5. **Accuracy targets** (proposed and justified under "Success criteria"). Re-set them in Week 8 once you have a baseline.
6. **Some course notebooks default to OpenAI** (LangChain Academy, parts of DeepLearning.AI). Switch them to Claude with the `langchain-anthropic` integration rather than opening a second paid API account. If a notebook only works with OpenAI, its spend counts toward the same €50 cap.
7. **Some tutorials use older Claude model names.** Anthropic's courses repo was archived in Aug 2026 and uses Claude 3 Haiku. Replace them with `claude-haiku-5-5`.

## How each week works

| Session | When | Hours |
|---|---|---|
| A | Weekday evening | ~2 h: learn (watch or read the main resource) |
| B | Second weekday evening | ~2 h: hands-on task |
| C | Weekend block | 4–5 h: project milestone, done-when check, "explain it" exercise |

Rules:
- Use one main resource per week and at most two extras. Open an extra only if you're stuck or finished early.
- Don't start the next week until this week's done-when box is ticked. Week 16 absorbs any slippage.
- Write the core code yourself. Use Claude to explain concepts and review your code.
- **Use only public or synthetic data, never employer data**, because of company data policy.

## Overview

| Week | Stage | Main resource | Project milestone |
|---|---|---|---|
| 1 | 1. LLM basics | Anthropic courses: API fundamentals | Environment, first API call, synthetic marketplace dataset |
| 2 | 1. LLM basics | Anthropic courses: prompt engineering | Question → SQL as structured output |
| 3 | 1. LLM basics | Anthropic courses: tool use | Model calls a read-only `run_sql` tool |
| 4 | 2. RAG | Claude cookbook: RAG guide | Metric dictionary retrieval |
| 5 | 2. RAG | Claude cookbook: text-to-SQL guide | Schema and example retrieval for SQL |
| 6 | 3. Evaluation + agents | DeepLearning.AI *Agentic AI*, M1–M2 (**Pro starts**) | Test set (40 questions) and evaluation harness v1 |
| 7 | 4. Single agent | DeepLearning.AI *Agentic AI*, M3 | Diagnostics agent with tools (ReAct loop) |
| 8 | 3. Evaluation | DeepLearning.AI *Agentic AI*, M4 | LLM-as-judge, error analysis, **checkpoint** |
| 9 | 4. Single agent | DeepLearning.AI *Agentic AI*, M5 (**certificate, Pro ends**) | Planning step and investigation memory |
| 10 | 5. Orchestration | LangChain Academy *Intro to LangGraph*, M1–2 | Agent rebuilt as a LangGraph graph |
| 11 | 5. Orchestration | LangChain Academy, M3–4 | Multi-agent with human approval |
| 12 | 4–5. MCP + memory | MCP *Build a server* + LangChain Academy M5 | KPI tools served over MCP, long-term memory |
| 13 | 6. Guardrails | OWASP Top 10 for LLM apps | SQL guard, injection tests, audit log |
| 14 | 7. Deployment | FastAPI tutorial + Docker | `/diagnose` API in a container |
| 15 | 7. Deployment | Claude cookbook: observability + cost | Tracing, cost tracking, final evaluation |
| 16 | Catch-up + capstone | — | Portfolio README, leadership one-pager, optional Olist run |
| 17–18 | Exam prep | NVIDIA NCP-AAI exam guide | Domain-to-project map, practice, exam |

## Success criteria

The plan works if, by the end, you have these four things. If time runs short, protect 1 and 2 first, then 3, then 4, following your goal order (build first, credential second).

1. **A deployed agent:** the KPI diagnostics agent behind a FastAPI endpoint in Docker, with tracing and per-request cost tracking (Weeks 14–15).
2. **Measured accuracy** on your 40-question test set (Weeks 6, 8, 15). Proposed targets:
   - **SQL execution accuracy ≥ 85%:** the agent's query returns the same result as your reference query.
   - **Root cause found ≥ 80%** of planted anomalies (right dimension and segment).
   - **Zero invented numbers** in the narrative, and faithfulness judged ≥ 90%.

   *Why these levels:* an analyst reviews every output and approves every query before it runs, so the agent has to be right most of the time, not always. But a made-up number in a leadership summary costs trust immediately, so that bar is zero. Re-set the first two after your Week 8 baseline.
3. **You can explain it:** each week ends with a short "explain it" exercise. Week 16 produces a one-page leadership summary and a 5-minute design walkthrough.
4. **NVIDIA NCP-AAI pass** after the plan (Weeks 17–18).

## API budget (cap: €50/month for model API usage; your Claude subscription is separate)

Claude API prices per million tokens (Anthropic first-party, checked 1 Dec 2026; confirm on the [pricing page](https://platform.claude.com/docs/en/about-claude/pricing)). EUR at the ECB rate of 27 Nov 2026 (1 EUR = 1.0957 USD):

| Model | Input | Output | Use it for |
|---|---|---|---|
| Claude Haiku 5.5 (`claude-haiku-5-5`) | $0.10 (≈ €0.09) | $0.50 (≈ €0.46) | Everyday development and most notebook exercises |
| Claude Sonnet 5.5 (`claude-sonnet-5-5`) | $2 (≈ €1.83) | $10 (≈ €9.13) | Final evaluation runs, LLM-as-judge, hard multi-agent steps |
| Claude Opus 5.5 (`claude-opus-5-5`) | $4 (≈ €3.65) | $20 (≈ €18.25) | Only occasional hard debugging; not needed for the plan |

Expected spend per stage (my estimates, not provider figures):

| Weeks | Stage | Estimate per month | Why |
|---|---|---|---|
| 1–3 | LLM basics | < €2 | Short Haiku calls |
| 4–5 | RAG | €1–5 | Embeddings are local and free; Haiku for generation |
| 6–9 | Evaluation + agents | €10–25 | An agent run is about 10–20k tokens; a 40-question evaluation sweep on Sonnet with a judge costs about €2–4. Allow up to ~8 sweeps a month |
| 10–13 | Orchestration + guardrails | €10–25 | Multi-agent runs use 2–3× more tokens |
| 14–15 | Deployment | €5–10 | Mostly infrastructure work |

**If a month would go over €50:**
1. Run development sweeps on Haiku, and Sonnet only for the final sweep each week.
2. Turn on prompt caching for the long system prompt and schema.
3. Cut development sweeps to a 15-question subset.
4. Run full sweeps through the Message Batches API, which costs 50% less.

Set a monthly usage limit in the Claude Console if your account offers one (check under the Console's limits/billing settings).

**Other paid items (outside the €50 API cap):**
- DeepLearning.AI Pro: $30/month billed monthly (≈ €27), for Weeks 6–9 only.
- NVIDIA exam: $200 (≈ €183).
- Optional NVIDIA prep course: $90 (≈ €82).

---

## Stage 1: LLM basics (Weeks 1–3, paced for your first time using an LLM API)

### Week 1: Set up and make your first API call

**Goal:** Call Claude from Python, and build the dataset the whole project will use.

- [ ] **Main resource:** [Anthropic courses: API fundamentals](https://github.com/anthropics/courses/tree/master/anthropic_api_fundamentals) (archived Aug 2026, still the clearest introduction; switch the model name to `claude-haiku-5-5`)
- Extras:
  - [Claude API quickstart](https://platform.claude.com/docs/en/get-started)
  - [DuckDB Python client](https://duckdb.org/docs/stable/clients/python/overview)
- [ ] **Hands-on task:**
  - [ ] Create a Claude Console account and API key.
  - [ ] Set up a project folder in Git with a Python virtual environment and the `anthropic` package.
  - [ ] Make the first call; try `max_tokens`, system prompts and streaming.
- [ ] **Project milestone:** write `generate_data.py`, which builds a synthetic marketplace in DuckDB:
  - tables: `listings`, `sellers`, `sessions`, `leads`, `orders` and a `daily_kpis` view, covering 12 months, 5 categories and 3 countries;
  - **plant 8 anomalies** (for example "Electronics × NL conversion −20% in week 32", or "lead volume drop from an app release on Android") and record each one in `anomalies.json`. These are the ground truth for your test set.
- [ ] **Done when:** one script prints a Claude reply, and DuckDB shows the planted anomalies in a simple SQL query.
- **Hours:** A 2 h (course notebooks 1–3) · B 2 h (setup + first calls) · C 4–5 h (data generator)
- [ ] **Explain it:** in 3 sentences, what are tokens, `max_tokens` and a system prompt?

### Week 2: Prompting and structured outputs

**Goal:** Turn a business question into valid SQL reliably.

- [ ] **Main resource:** [Anthropic courses: prompt engineering interactive tutorial](https://github.com/anthropics/courses/tree/master/prompt_engineering_interactive_tutorial). Do the chapters on clear instructions, roles, XML tags, examples and output formatting.
- Extra: [Claude cookbook: tool use with Pydantic](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/tool_use_with_pydantic.ipynb)
- [ ] **Hands-on task:** finish the tutorial exercises, then write a prompt that returns `{sql, assumptions}` as validated JSON.
- [ ] **Project milestone:** `ask.py "Which category had the lowest conversion last week?"` produces SQL, runs it on DuckDB and prints the table. Include the schema in the prompt.
- [ ] **Done when:** 8 of 10 handwritten questions return correct results.
- **Hours:** A 2 h · B 2 h · C 4 h
- [ ] **Explain it:** why do structured outputs matter more than clever wording for analytics?

### Week 3: Tool use

**Goal:** Let the model decide when to query the data.

- [ ] **Main resource:** [Anthropic courses: tool use](https://github.com/anthropics/courses/tree/master/tool_use)
- Extra: [Claude docs: tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [ ] **Hands-on task:** finish the course's tool-use notebooks.
- [ ] **Project milestone:**
  - [ ] Define `run_sql(query)` and `describe_table(name)` as tools, on a **read-only** DuckDB connection.
  - [ ] Write a loop that keeps calling until the model gives a final answer.
  - [ ] Log every tool call.
- [ ] **Done when:** "Why did NL conversion drop in week 32?" leads the model to make several tool calls on its own and land near the planted cause.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** what's the difference between a workflow and an agent? Use [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (Dec 2024, older than 12 months but still the standard reference).

## Stage 2: Retrieval (Weeks 4–5)

### Week 4: RAG fundamentals

**Goal:** Ground the agent in metric definitions, not guesses.

- [ ] **Main resource:** [Claude cookbook: retrieval-augmented generation guide](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/retrieval_augmented_generation)
- Extra: [sentence-transformers](https://www.sbert.net/) (free local embeddings)
- [ ] **Hands-on task:** work through the guide. Compare basic retrieval with summary-indexed retrieval and reranking.
- [ ] **Project milestone:**
  - [ ] Write a `metrics/` folder of Markdown definitions (conversion, lead rate, take rate, etc.), with formula, grain, filters and owner, like a dbt semantic layer.
  - [ ] Embed the definitions locally and retrieve the right one into the prompt.
- [ ] **Done when:** questions that use business terms ("lead quality", "vibrancy") retrieve the right definition 9 times out of 10.
- **Hours:** A 2 h · B 2 h · C 4 h
- [ ] **Explain it:** when does RAG help and when does it hurt? Give one example of each from your own data.

### Week 5: Text-to-SQL done properly

**Goal:** Make the SQL step measurable.

- [ ] **Main resource:** [Claude cookbook: text-to-SQL guide](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/text_to_sql) (includes an `evaluation` folder)
- Extra: [Claude cookbook: contextual embeddings](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/contextual-embeddings)
- [ ] **Hands-on task:** run the guide, including its evaluation folder, and note how it scores SQL.
- [ ] **Project milestone:** add retrieval of the relevant tables and of 3 similar question→SQL examples. Add a self-check step that re-runs the query when it errors or returns 0 rows.
- [ ] **Done when:** the 10 Week 2 questions plus 10 new ones are all answered with logged SQL, and you have written down your first accuracy number.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** why is "the query ran" different from "the answer is right"?

## Stages 3–4: Evaluation and single agent (Weeks 6–9, DeepLearning.AI Pro window)

> **Subscribe to DeepLearning.AI Pro at the start of Week 6 and cancel at the end of Week 9** (one month, $30 ≈ €27). The [Agentic AI course](https://www.deeplearning.ai/courses/agentic-ai) (Andrew Ng, updated 30 Oct 2026, 9 h 55 min, 5 modules) is free to watch. Pro adds the graded labs and the certificate.

### Week 6: Agentic workflows, reflection and your test set

**Goal:** Build the test set before the agent gets complicated.

- [ ] **Main resource:** DeepLearning.AI *Agentic AI*, Module 1 (introduction to agentic workflows) and Module 2 (reflection), with graded labs.
- Extra: [Anthropic courses: prompt evaluations](https://github.com/anthropics/courses/tree/master/prompt_evaluations)
- [ ] **Hands-on task:** finish the M1–M2 lessons and the M2 graded lab.
- [ ] **Project milestone:** create `eval/questions.jsonl` with **40 questions**, each with a reference SQL answer and, for the anomaly questions, the expected root cause from `anomalies.json`. Write `run_eval.py` to measure execution accuracy, and add a reflection step ("check your SQL against the definition").
- [ ] **Done when:** `run_eval.py` prints a baseline score, with and without reflection.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** what did reflection change in your score, and what did it cost in tokens?

### Week 7: Tool use, code execution and MCP concepts

**Goal:** Turn the script into a diagnostics agent.

- [ ] **Main resource:** DeepLearning.AI *Agentic AI*, Module 3 (tool use, code execution, MCP), with graded lab.
- Extra: [Microsoft AI Agents for Beginners: lesson 04, tool use](https://github.com/microsoft/ai-agents-for-beginners/tree/main/04-tool-use)
- [ ] **Hands-on task:** finish M3 and its graded lab.
- [ ] **Project milestone:**
  - [ ] Add the tools `decompose_metric(metric, period, dims)`, `compare_periods(...)` and `get_definition(term)`.
  - [ ] The agent follows a ReAct loop: spot the change → break it down by dimension → drill into the largest contributor → state the cause with numbers.
- [ ] **Done when:** the agent finds the right root cause for at least 5 of the 8 planted anomalies.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** sketch the agent loop for a non-technical stakeholder in 5 boxes.

### Week 8: Evaluation, error analysis and the checkpoint

**Goal:** Measure the whole agent, not just the SQL.

- [ ] **Main resource:** DeepLearning.AI *Agentic AI*, Module 4 (practical tips: evaluations, error analysis, latency and cost)
- Extras:
  - [DeepEval: getting started](https://deepeval.com/docs/getting-started)
  - [RAGAS docs](https://docs.ragas.io/en/stable/)
- [ ] **Hands-on task:** finish M4. Set up one LLM-as-judge metric for **narrative faithfulness** (every number in the summary appears in a tool result).
- [ ] **Project milestone:** run the eval on Sonnet 5.5. Group the failures into types (wrong table, wrong grain, missed segment, invented number) and fix the biggest type.
- [ ] **Done when:** you have a scorecard with execution accuracy, root-cause rate, faithfulness and cost per question, and re-set targets.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** which failure type surprised you, and what does it say about using AI for analytics?

> **Week 8 checkpoint: keep going free, or switch to a paid course?**
> - **Keep going free** if all three hold: at least 6 of Weeks 1–8 have their done-when box ticked; the eval harness runs and gives a baseline; you've averaged 7 or more hours a week.
> - **Switch to a paid course** if any of these hold: 4 or fewer weeks are done; you've been stuck on the same blocker for 2+ weeks; or you keep skipping the evaluation work. Options from [agentic-ai-courses.md](agentic-ai-courses.md): Cornell (starts every two weeks, closest to analytics), BITS Pilani (production engineering), or JHU Agentic AI (if it confirms its schedule).
> - Either way, keep the project; a course would add structure around it.

### Week 9: Planning, multi-agent patterns and the certificate

**Goal:** Add planning and memory, and earn the certificate.

- [ ] **Main resource:** DeepLearning.AI *Agentic AI*, Module 5 (patterns for highly autonomous agents: planning and multi-agent), with its graded assignment.
- Extra: [Claude cookbook: orchestrator-workers pattern](https://github.com/anthropics/claude-cookbooks/blob/main/patterns/agents/orchestrator_workers.ipynb)
- [ ] **Hands-on task:** finish M5 and any remaining graded items. **Download the certificate, then cancel Pro.**
- [ ] **Project milestone:** the agent writes a short investigation plan before calling tools. It saves past investigations (question, cause, SQL) to a file and checks them first.
- [ ] **Done when:** the certificate is earned, and the agent gets at least 6 of the 8 anomalies right.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** when should an agent plan first, and when should it just act?

## Stage 5: Orchestration and human-in-the-loop (Weeks 10–12)

Main course: [LangChain Academy: Introduction to LangGraph](https://academy.langchain.com/courses/intro-to-langgraph) (free, 55 lessons, 6 h of video; [code repo](https://github.com/langchain-ai/langchain-academy) updated 24 Nov 2026). Use Claude through [langchain-anthropic](https://docs.langchain.com/oss/python/integrations/chat/anthropic) instead of the default OpenAI key.

### Week 10: Graphs, state and memory

**Goal:** Rebuild the agent as an explicit graph.

- [ ] **Main resource:** LangChain Academy Module 1 (graph, chain, router, agent, agent with memory) and Module 2 (state and memory).
- Extra: [Microsoft AI Agents for Beginners: lesson 07, planning design](https://github.com/microsoft/ai-agents-for-beginners/tree/main/07-planning-design)
- [ ] **Hands-on task:** do the M1–M2 notebooks with Claude as the model.
- [ ] **Project milestone:** port the agent into LangGraph with the nodes `plan → query → analyse → narrate`, typed state and message trimming.
- [ ] **Done when:** the graph version matches or beats the Week 9 eval score.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** what does a graph give you that a while-loop doesn't?

### Week 11: Human-in-the-loop and multi-agent

**Goal:** Put a person in charge of what runs.

- [ ] **Main resource:** LangChain Academy Module 3 (streaming, breakpoints, editing state, human feedback) and Module 4 (parallelisation, sub-graphs, map-reduce).
- Extra: [Microsoft AI Agents for Beginners: lesson 08, multi-agent](https://github.com/microsoft/ai-agents-for-beginners/tree/main/08-multi-agent)
- [ ] **Hands-on task:** do the M3–M4 notebooks.
- [ ] **Project milestone:**
  - [ ] Split the work across three agents: Planner, SQL Analyst (drills into segments in parallel with map-reduce) and Narrator.
  - [ ] Add a **breakpoint for approval:** a person approves each SQL query before it runs, and can edit it.
- [ ] **Done when:** one end-to-end run pauses for your approval, then produces a leadership summary. The eval score stays at or above Week 10.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** why does human approval make an analytics agent usable at work sooner?

### Week 12: MCP server and long-term memory

**Goal:** Make your KPI tools reusable by any agent.

- [ ] **Main resource:** [MCP: Build a server](https://modelcontextprotocol.io/docs/develop/build-server) (Python SDK 2.0+; [SDK repo](https://github.com/modelcontextprotocol/python-sdk) updated 17 Nov 2026)
- Extras:
  - LangChain Academy Module 5 (long-term memory)
  - [Microsoft AI Agents for Beginners: lesson 11, agentic protocols](https://github.com/microsoft/ai-agents-for-beginners/tree/main/11-agentic-protocols)
- [ ] **Hands-on task:** build the tutorial's example server, then connect it to Claude Desktop.
- [ ] **Project milestone:**
  - [ ] Build `kpi-mcp-server`, exposing `get_definition`, `decompose_metric` and `compare_periods`.
  - [ ] The LangGraph agent calls the tools over MCP.
  - [ ] Store long-term memory of past investigations.
- [ ] **Done when:** both Claude Desktop and your agent can use the KPI tools, and the eval score holds.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** what problem does MCP solve for a company with 20 data tools?

## Stage 6: Guardrails and governance (Week 13)

### Week 13: Make it safe to trust

**Goal:** Defend against the main LLM risks.

- [ ] **Main resource:** [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/). The 2025 list was checked; a [2026 edition page](https://genai.owasp.org/top-10-for-llm-applications-2026/) also exists but wasn't read, so use the newer one if it supersedes 2025.
- Extras:
  - [Microsoft lesson 06, building trustworthy agents](https://github.com/microsoft/ai-agents-for-beginners/tree/main/06-building-trustworthy-agents)
  - [Microsoft lesson 18, securing AI agents](https://github.com/microsoft/ai-agents-for-beginners/tree/main/18-securing-ai-agents)
- [ ] **Hands-on task:** map each OWASP risk to your agent. Mark the ones that apply: prompt injection, sensitive information disclosure, excessive agency, unbounded consumption.
- [ ] **Project milestone:**
  - [ ] A SQL guard that allows only `SELECT` on approved tables, with row limits and a query timeout.
  - [ ] A PII check on outputs.
  - [ ] 10 adversarial cases (for example an injected instruction in a listing title) added to the test set.
  - [ ] An audit log with question, plan, SQL, approver, answer and cost.
- [ ] **Done when:** every adversarial case is blocked or handled, and the main eval score holds.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** write the half-page "governance" section you'd show a data protection officer.

## Stage 7: Deployment, monitoring and cost (Weeks 14–15)

### Week 14: API and container

**Goal:** Run the agent as a service.

- [ ] **Main resource:** [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) (first steps, request body, response model) and [FastAPI in containers](https://fastapi.tiangolo.com/deployment/docker/)
- Extras:
  - [Docker: get started](https://docs.docker.com/get-started/) (new to Docker: do this first, in session A)
  - [Microsoft lesson 10, AI agents in production](https://github.com/microsoft/ai-agents-for-beginners/tree/main/10-ai-agents-production)
- [ ] **Hands-on task:** finish the Docker basics and the FastAPI first steps.
- [ ] **Project milestone:**
  - [ ] Build a `POST /diagnose` endpoint (question in; plan, SQL, findings and summary out) and a `POST /approve` endpoint for the approval step.
  - [ ] Write a Dockerfile.
  - [ ] Keep secrets in environment variables.
- [ ] **Done when:** `docker run` starts the service locally, and a `curl` request returns a diagnosis.
- **Hours:** A 2 h (Docker) · B 2 h (FastAPI) · C 4–5 h
- [ ] **Explain it:** what changes between a notebook and a service someone else can call?

### Week 15: Observability, cost and the final evaluation

**Goal:** Prove the agent works and know what it costs.

- [ ] **Main resource:** Claude cookbook notebooks on [OpenTelemetry tracing](https://github.com/anthropics/claude-cookbooks/blob/main/observability/opentelemetry_tracing.ipynb), [usage and cost API](https://github.com/anthropics/claude-cookbooks/blob/main/observability/usage_cost_api.ipynb) and [cost optimisation](https://github.com/anthropics/claude-cookbooks/blob/main/cost_optimization/cost_optimization.ipynb)
- Extras:
  - [Langfuse docs](https://langfuse.com/docs) (open-source tracing, can run locally in Docker)
  - LangChain Academy Module 6 (deployment)
- [ ] **Hands-on task:** add tracing so each request shows its plan, tool calls, tokens and cost.
- [ ] **Project milestone:**
  - [ ] Turn on prompt caching for the system prompt and schema.
  - [ ] Run the **final evaluation on Sonnet 5.5**.
  - [ ] Optional: deploy the container to a cloud service you can use for free (for example Google Cloud Run; check the current free tier first). Otherwise, the local Docker service counts as deployed for this plan.
- [ ] **Done when:** the final scorecard meets or explains the targets (execution ≥ 85%, root cause ≥ 80%, zero invented numbers), and cost per diagnosis is known.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** a 3-line "cost per diagnosis vs analyst hours saved" estimate.

## Week 16: Catch-up and capstone

**Goal:** Close gaps and package the work.

- [ ] **Main resource:** none new. Use this week for any unticked done-when boxes first.
- Extra: [Olist Brazilian e-commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (needs a free Kaggle account; secondary sources describe about 100k orders from 2016–2018 with seller and review tables under CC BY-NC-SA 4.0, but Kaggle's page didn't render for checking, so confirm the licence there)
- [ ] **Hands-on task:** finish anything left from Weeks 1–15.
- [ ] **Project milestone:**
  - [ ] A portfolio README with an architecture diagram, scorecard, cost and lessons.
  - [ ] A 5-minute demo recording.
  - [ ] A **one-page leadership summary**: problem, design, guardrails, results, cost, next steps.
  - [ ] Optional: point the agent at Olist to show it works on real data.
- [ ] **Done when:** someone else could clone the repo and run it, and you can give the 5-minute walkthrough without notes.
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** give the walkthrough to a friend or colleague (no company data involved).

## Weeks 17–18: NVIDIA NCP-AAI exam prep

[NVIDIA-Certified Professional: Agentic AI](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/): $200 (≈ €183), 60–70 questions, 120 minutes, remotely proctored, valid 2 years. These figures come from a summary of the page, not its verbatim text. When checked on 1 Dec 2026, the page showed both "Register for Exam" and "(Coming soon)", so **confirm that registration is open before planning these weeks.**

### Week 17: Map the exam to what you built

**Goal:** Find your gaps.

- [ ] **Main resource:** the NCP-AAI exam guide on the NVIDIA page above.
- Extra: NVIDIA's *Building Agentic AI Applications With LLMs* ($90 ≈ €82, 8 h, self-paced; optional)
- [ ] **Hands-on task:** fill in a table of exam domain → plan week → confidence (1–5). The domains and weights recorded in [agentic-ai-courses.md](agentic-ai-courses.md) are:
  - architecture 15%
  - development 15%
  - evaluation and tuning 13%
  - deployment and scaling 13%
  - cognition, planning and memory 10%
  - knowledge integration 10%
  - NVIDIA platform 7%
  - run and monitor 5%
  - safety 5%
  - human oversight 5%
- [ ] **Project milestone:** none. Study the NVIDIA platform domain (7%), the one area this plan doesn't cover.
- [ ] **Done when:** every domain is at confidence 3 or higher.
- **Hours:** A 2 h · B 2 h · C 4 h

### Week 18: Practice and sit the exam

**Goal:** Pass.

- [ ] **Main resource:** your own project notes and scorecards, plus NVIDIA's exam page for any practice material.
- [ ] **Hands-on task:** re-explain each "explain it" answer from Weeks 1–16 out loud, then review your weakest two domains.
- [ ] **Project milestone:** book and take the exam.
- [ ] **Done when:** you've sat the exam.
- **Hours:** A 2 h · B 2 h · C exam (2 h) + review

## Optional later topics (not in this plan)

- **Fine-tuning small models**, when prompting and RAG stop improving a narrow task. See the [cookbook finetuning folder](https://github.com/anthropics/claude-cookbooks/tree/main/finetuning) and the self-paced module in the JHU programme.
- **Multimodal**: reading charts and dashboards as images.
- **Claude Agent SDK**: a batteries-included agent harness. See the [cookbook claude_agent_sdk folder](https://github.com/anthropics/claude-cookbooks/tree/main/claude_agent_sdk).
- **Applying this at work**: only through Booking-approved tools and data access, after checking internal AI policy.

## How the links were checked (1 Dec 2026)

- **GitHub repositories:** last-push dates checked with the GitHub API. All were updated in Nov 2026, except anthropics/courses, which was archived on 28 Aug 2026. Folder names were confirmed with the API.
- **Web pages, verified by HTTP request and content read:**
  - DeepLearning.AI *Agentic AI*: modules, "Updated Oct 30, 2026", Pro $25/month billed annually or $30/month billed monthly.
  - LangChain Academy *Intro to LangGraph*: free; 55 lessons; module list confirmed.
  - Anthropic *Building effective agents* (published 19 Dec 2024).
  - OWASP LLM Top 10 (2025 list).
  - MCP build-server tutorial (Python SDK 2.0+).
  - Claude quickstart.
- **Pages that loaded (HTTP 200) but whose content wasn't read:** FastAPI, Docker, DuckDB, RAGAS, DeepEval, Langfuse, sentence-transformers, langchain-anthropic, Claude pricing and tool-use docs, OWASP 2026.
- **Claude API prices:** from Anthropic's model table dated 3 Nov 2026. Confirm on the pricing page.
- **Not fully verified:**
  - NVIDIA exam details and registration status (from a summary of the page).
  - Olist dataset contents and licence (Kaggle didn't render; secondary sources only).
  - Free tiers of cloud hosting, LangSmith and Langfuse Cloud.
  - Whether your Claude Console offers a monthly spend limit.

## Progress log

| Week | Hours spent | Done-when ticked? | Blockers | Link to code / notes |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 (checkpoint) | | | | |
| 9 | | | | |
| 10 | | | | |
| 11 | | | | |
| 12 | | | | |
| 13 | | | | |
| 14 | | | | |
| 15 | | | | |
| 16 | | | | |
| 17 | | | | |
| 18 | | | | |
