# Agentic AI study plan v2: learn by building

**Version 2, 1 December 2026.** Built from [v1](agentic-ai-study-plan.md), which stays unchanged, using the improvements you approved. **Updated 1 Dec 2026** with free university lectures (item 10 below). All links were checked on 1 Dec 2026 (see the end of this file).
**Companion file:** [agentic-ai-courses.md](agentic-ai-courses.md) (paid options if the Week 8 checkpoint says to switch).

## What changed from v1

1. **A rough working agent by Week 2.** v1's Weeks 1–3 became Weeks 1–2. From Week 3, every week upgrades one part of *your* agent instead of starting a new topic.
2. **Each week starts with a problem your agent has.** For example, "your agent confuses metric terms" leads to "this week: retrieval for definitions". The stage order is unchanged.
3. **Primer → build → why it worked.** Each week opens with a primer of about 30–45 minutes, and building starts the same evening. Deeper reading comes after the build.
4. **Two new fields every week: Demo and Build-log prompt.** The log post takes 15–20 minutes inside the weekend session.
5. **A scorecard that shows your progress.** From Week 2 you re-run your test questions every week, and the progress log tracks accuracy and cost per question.
6. **Bonus "level up" challenges** every week. They're optional and outside the 8–10 hours.
7. **Courses now support what you're building.** The modules are mapped to each week's upgrade. Because Weeks 1–3 were merged, the **DeepLearning.AI Pro window moved from Weeks 6–9 to Weeks 5–8.** It is still one contiguous month, and it now ends at the Week 8 checkpoint.
8. **The freed week is now Week 13, a polish and catch-up week before deployment.** The plan is still 16 weeks plus 2 exam-prep weeks.
9. **The Week 8 checkpoint adds a new condition:** at least 6 weekly demos shipped.
10. **Free university lectures added** (1 Dec 2026). v1 and the first v2 used only company material, although the brief asked for university material too. 16 weeks now each have one optional **University lecture** from:
    - Stanford (CME 295, Autumn 2026)
    - Carnegie Mellon (11-768 *AI Agents*, Fall 2026)
    - UC Berkeley (*Agentic AI* MOOC, Fall 2025)

    They don't replace any main resource. See "University lectures in this plan" below.

**Unchanged from v1:**
- the stages, resources and links;
- the KPI diagnostics agent project and its synthetic dataset;
- the €50/month API cap;
- the credentials: DeepLearning.AI Pro certificate and NVIDIA NCP-AAI;
- the four success criteria and targets;
- the public/synthetic-data-only rule;
- the six fields per week with checkboxes.

## Assumptions (carried over from v1)

1. **Length:** 16 weeks (14 build weeks, the Week 13 polish week, the Week 16 capstone week), then Weeks 17–18 for NVIDIA exam prep.
2. **Models:** Claude API. Develop with **Claude Haiku 5.5** and run final evaluations with **Claude Sonnet 5.5**.
3. **Embeddings:** free and local, using sentence-transformers. The Claude API has no embeddings endpoint.
4. **Data:** synthetic data you generate in Week 1, with 8 planted anomalies as ground truth. The public Olist dataset is an optional real-data test in Week 16.
5. **Notebooks that default to OpenAI:** run them with Claude through `langchain-anthropic`. Any OpenAI spend counts toward the same €50 cap.
6. **Tutorials with old model names:** swap them to `claude-haiku-5-5`. Anthropic's courses repo was archived in Aug 2026.

## How every week works

| Session | When | What happens |
|---|---|---|
| A | Weekday evening, ~2 h | **Primer** (about 30–45 min), then start building that same evening |
| B | Weekday evening, ~2 h | **Build** |
| C | Weekend, 4–5 h | Finish the milestone, check the done-when box, record the **demo**, write the **build-log post** (15–20 min), re-run the **scorecard** |
| Bonus | Extra time, only if you want it | **Level-up challenge** |

**If a week runs short:** drop the bonus first, then the log post. Always keep the working agent and the weekly demo.

**Each week also includes:**
- **After the build, why it worked:** deeper reading. Do it after the build, or earlier only if you're stuck.
- **Explain it:** a short exercise for your third success criterion.

**University lectures** are optional deep-dives of 44–107 minutes. Watch them in the "after the build" time, split across the week if needed (1.25–1.5× speed works well). If the week is already full, move the lecture to bonus time, so the core week stays at 8–10 hours.

**Rules carried over from v1:**
- Use one main resource a week.
- Write the core code yourself, and use Claude to explain and review.
- **Use only public or synthetic data, never employer data**, because of company data policy.

**Build-log template** (GitHub README or LinkedIn):
> *Week N: I built … · Score: _ / 8 anomalies, _% SQL accuracy, €_ per question · It broke when … · Next week: …*

## Overview

| Week | Problem your agent has | Upgrade | Main resource | Demo |
|---|---|---|---|---|
| 1 | You have data but no AI | Data, first API call, question → SQL | Anthropic courses: API fundamentals | Question → SQL → table screenshot |
| 2 | You still decide what to query | **First agent, rough end to end** | Anthropic courses: tool use | Agent answering an anomaly question, plus first score |
| 3 | It confuses business terms | Metric-definition retrieval (RAG) | Claude cookbook: RAG | Before/after answer on "lead quality" |
| 4 | Queries run but give the wrong answer | Proper text-to-SQL | Claude cookbook: text-to-SQL | Score jump on 20 questions |
| 5 | You can't tell if a change helped | 40-question test set and harness (**Pro starts**) | DeepLearning.AI M1–M2 | Baseline scorecard |
| 6 | It writes giant fragile SQL | Analytics tools and a ReAct loop | DeepLearning.AI M3 | Trace of a metric breakdown |
| 7 | Nobody checks the numbers it writes | LLM-as-judge and error analysis | DeepLearning.AI M4 | Failure-type chart |
| 8 | It acts before thinking | Planning and memory (**certificate, Pro ends, checkpoint**) | DeepLearning.AI M5 | Certificate plus a plan trace |
| 9 | The loop code is getting messy | LangGraph graph | LangChain Academy M1–2 | Graph screenshot |
| 10 | It runs queries nobody approved | Multi-agent with human approval | LangChain Academy M3–4 | Clip of the approval pause |
| 11 | Only your script can use your KPI tools | MCP server and long-term memory | MCP *Build a server* | Claude Desktop using your tools |
| 12 | You haven't attacked it yet | Guardrails, red team, audit log | OWASP Top 10 for LLM apps | Attack-blocked table |
| 13 | Your weakest score category | **Polish and catch-up** | Your own error analysis | Scorecard improvement |
| 14 | Only you can run it | FastAPI and Docker | FastAPI tutorial + Docker | `curl` call to `/diagnose` |
| 15 | You don't know what it costs | Tracing, cost, final evaluation | Claude cookbook: observability | Trace and cost per diagnosis |
| 16 | Nobody else has seen it | Capstone and catch-up | — | 5-minute demo video |
| 17–18 | — | NVIDIA exam prep | NCP-AAI exam guide | Exam booked and taken |

## University lectures in this plan

All three are free on YouTube, and every lecture below was checked on 1 Dec 2026 (title, upload date, length).

| Course | University | Term | Course page | Lectures used (week) |
|---|---|---|---|---|
| CME 295 *Transformers & Large Language Models* (Afshine and Shervine Amidi) | Stanford (posted by Stanford Online) | Autumn 2026 | [cme295.stanford.edu](https://cme295.stanford.edu/) | L2 LLMs (W1) · L1 Transformers (W3) · L7 LLM evaluation (W7) · L6 AI agents (W11) · L5 LLM systems (W17) |
| 11-768 *AI Agents* (Graham Neubig, Daniel Fried) | Carnegie Mellon | Fall 2026, still running; 14 lectures posted so far | [cmu-agents.com](https://www.cmu-agents.com/) · [YouTube playlist](https://www.youtube.com/playlist?list=PLSN0qpDfUvTM) | L1 What are agents (W2) · L3 Long context (W4) · L2 Tool use (W6) · L5 Planning & multi-agent (W8) · L4 Memory (W11, alternative) · L13 Agentic safety (W12) · L14 Lessons from OpenHands (W14) |
| CS294-196 *Agentic AI* MOOC (Dawn Song) | UC Berkeley | Fall 2025 (Sep–Dec 2025, so just over 12 months old) | [agenticai-learning.org/f25](https://agenticai-learning.org/f25) | Agent evaluation (W5) · System design (W9) · Multi-agent AI (W10) · Safety & security (W12, alternative) · Deploying real-world agents (W13) · Noise in benchmarks (W15) |

**Considered but not added:**
- **Stanford CS329Z *Engineering AI Agents* (Fall 2026):** recordings appear to be Canvas-only, for enrolled students.
- **Stanford CS329A *Self-Improving AI Agents* (Autumn 2025):** research-paper focus, and no public video link on its page.
- **MIT 6.S191:** general deep learning, not agents.

## Success criteria (unchanged from v1)

If time runs short, protect 1 and 2 first, then 3, then 4.

1. **A deployed agent:** FastAPI in Docker, with tracing and cost per request (Weeks 14–15).
2. **Measured accuracy on your 40-question test set.** Targets:
   - **SQL execution accuracy ≥ 85%**;
   - **root cause found ≥ 80%** of the planted anomalies;
   - **zero invented numbers**, with faithfulness ≥ 90%.

   An analyst reviews every output and approves every query, so the agent has to be right most of the time, not always. But one invented number in a leadership summary costs trust immediately, so that bar is zero. Re-set the first two after your Week 7 baseline.
3. **You can explain it:** a weekly "explain it" exercise, then a one-page leadership summary and a 5-minute walkthrough in Week 16.
4. **NVIDIA NCP-AAI pass** (Weeks 17–18).

## API budget (unchanged: €50/month for model API usage; your Claude subscription is separate)

Claude API prices per million tokens (checked 1 Dec 2026; [pricing page](https://platform.claude.com/docs/en/about-claude/pricing)). EUR at the ECB rate of 27 Nov 2026 (1 EUR = 1.0957 USD):
- **Haiku 5.5:** $0.10 / $0.50 (≈ €0.09 / €0.46)
- **Sonnet 5.5:** $2 / $10 (≈ €1.83 / €9.13)
- **Opus 5.5:** $4 / $20 (≈ €3.65 / €18.25)

Estimated spend (my estimates):
- **Weeks 1–4:** under €5 a month.
- **Weeks 5–12:** €10–25 a month. The weekly scorecard re-runs add about €1–3 per run on Haiku; save Sonnet for the end-of-week run.
- **Weeks 13–15:** €5–15 a month.

**If a month would go over €50:**
1. Run development sweeps on Haiku.
2. Turn on prompt caching for the schema and system prompt.
3. Use a 15-question development subset.
4. Send full sweeps through the Message Batches API (50% off).

**Outside the cap:**
- DeepLearning.AI Pro: $30/month (≈ €27), Weeks 5–8 only.
- NVIDIA exam: $200 (≈ €183).
- Optional NVIDIA prep course: $90 (≈ €82).

---

## Stage 1: Get something working (Weeks 1–2)

### Week 1: Data, first call, question → SQL

**Problem:** you have no data and no AI yet. **Goal:** by Sunday, a question in plain English returns a SQL result table.

- [ ] **Main resource:**
  - **Primer (~40 min):** [Anthropic courses: API fundamentals](https://github.com/anthropics/courses/tree/master/anthropic_api_fundamentals), notebooks 1–2 only.
  - **After the build:**
    - [prompt engineering tutorial](https://github.com/anthropics/courses/tree/master/prompt_engineering_interactive_tutorial) (instructions, XML tags, examples, output format)
    - [cookbook: tool use with Pydantic](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/tool_use_with_pydantic.ipynb) (structured outputs)
    - [Claude API quickstart](https://platform.claude.com/docs/en/get-started)
    - [DuckDB Python client](https://duckdb.org/docs/stable/clients/python/overview)
- [ ] **University lecture (optional deep-dive):** [Stanford CME 295 *Transformers & LLMs*, Autumn 2026, Lecture 2: Large Language Models](https://www.youtube.com/watch?v=GaIeu3npx04) (103 min). Covers how LLMs work: context length, temperature, sampling. It backs up this week's "explain it" on tokens and `max_tokens`.
- [ ] **Hands-on task:**
  - [ ] Session A: create a Console API key; set up a Git repo, a virtual environment and the `anthropic` package; make your first call.
  - [ ] Session B: write `generate_data.py`, which builds a synthetic marketplace in DuckDB:
    - tables: `listings`, `sellers`, `sessions`, `leads`, `orders` and a `daily_kpis` view;
    - 12 months of data, 5 categories, 3 countries;
    - **8 planted anomalies**, recorded in `anomalies.json`.
- [ ] **Project milestone:** `ask.py "<question>"`:
  - [ ] Claude returns `{sql, assumptions}` as structured JSON (schema in the prompt).
  - [ ] The script runs the SQL and prints the table.
- [ ] **Done when:** 8 of 10 handwritten questions return correct tables, and a simple SQL query shows each planted anomaly.
- [ ] **Demo:** screenshot of a question → SQL → result table.
- [ ] **Build-log prompt:** *"Week 1: I generated a fake marketplace with 8 hidden problems and asked it questions in English…"*
- **Hours:**
  - A: 2 h (40 min primer + setup and first call)
  - B: 2 h (data generator)
  - C: 4–5 h (`ask.py`, demo, log)
- [ ] **Explain it:** what are tokens, `max_tokens` and a system prompt? Three sentences.
- **Bonus:** add 4 more anomaly types (seasonality, a pricing change, one seller fraud spike, a tracking outage), so later weeks have harder cases.

### Week 2: Your first agent, rough but working end to end

**Problem:** you can turn a question into SQL, but *you* still decide what to query. **Goal:** the model decides what to query, end to end. Rough is fine.

- [ ] **Main resource:**
  - **Primer (~35 min):** [Anthropic courses: tool use](https://github.com/anthropics/courses/tree/master/tool_use), first two lessons (what tools are, and the call → result → answer loop).
  - **After the build:** the rest of the tool-use lessons; [Claude tool-use docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview); [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (Dec 2024): which of its patterns did you just build?
- [ ] **University lecture (optional deep-dive):** [CMU 11-768 *AI Agents*, Fall 2026, Lecture 1: What are agents and how do they work?](https://www.youtube.com/watch?v=UwfjzyLnvMg) (67 min). The academic version of what you just built.
- [ ] **Hands-on task:**
  - [ ] Give the model a **read-only** `run_sql(query)` tool on your DuckDB data.
  - [ ] Write the loop that keeps calling until the model gives a final answer.
  - [ ] Print every tool call.
- [ ] **Project milestone:** `agent.py "Why did NL conversion drop in week 32?"` makes its own SQL calls and replies with numbers.
- [ ] **Done when:**
  - [ ] 3 questions run end to end without crashing (correctness isn't required yet).
  - [ ] You've written down your **first score**: how many of the 8 anomalies it gets right. This starts your scorecard.
- [ ] **Demo:** a terminal recording or screenshot of the agent answering one anomaly question, plus your first score (for example "3 / 8").
- [ ] **Build-log prompt:** *"Week 2: my first agent answered '…'. It got _ of 8 right. It broke when… Next week: …"*
- **Hours:**
  - A: 2 h (35 min primer + 85 min build)
  - B: 2 h build
  - C: 4–5 h (make it sturdier, demo, log post)
- [ ] **Explain it:** what's the difference between your Week 1 script and this week's agent?
- **Bonus:** add a `describe_table` tool and remove the schema from the prompt, so the agent has to discover the tables itself. Does the score go up or down?

## Stage 2: Make it understand your business (Weeks 3–4)

### Week 3: Metric definitions with retrieval (RAG)

**Problem:** your agent confuses "conversion", "lead rate" and "lead quality". **Goal:** it looks up the right definition before querying.

- [ ] **Main resource:**
  - **Primer (~40 min):** [Claude cookbook: RAG guide](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/retrieval_augmented_generation), up to and including basic retrieval.
  - **After the build:** the rest of the guide (summary indexing, reranking); [sentence-transformers](https://www.sbert.net/).
- [ ] **University lecture (optional deep-dive):** [Stanford CME 295 *Transformers & LLMs*, Autumn 2026, Lecture 1: Transformers](https://www.youtube.com/watch?v=114i2Kz-LZA) (104 min). Covers tokenization, embeddings and attention: why embeddings can find the right metric definition.
- [ ] **Hands-on task:**
  - [ ] Write a `metrics/` folder of Markdown definitions (formula, grain, filters, owner), like a dbt semantic layer.
  - [ ] Embed the definitions locally with sentence-transformers.
- [ ] **Project milestone:** add a `get_definition(term)` tool that retrieves the best definition into the agent's context.
- [ ] **Done when:** questions that use business terms retrieve the right definition 9 times out of 10, and your anomaly score is the same or better.
- [ ] **Demo:** before/after answers to "How did lead quality change last month?"
- [ ] **Build-log prompt:** *"Week 3: my agent now reads a metric dictionary before it queries. Score went from _ to _."*
- **Hours:** A 2 h (40 min primer + build) · B 2 h · C 4–5 h
- [ ] **Explain it:** when does RAG help, and when does it hurt? Give one example of each from your data.
- **Bonus:** combine keyword search with embeddings (hybrid search) and compare retrieval hit rates.

### Week 4: Text-to-SQL done properly

**Problem:** queries run, but some answers are wrong (wrong grain, wrong table, wrong filters). **Goal:** make the SQL step measurable and better.

- [ ] **Main resource:**
  - **Primer (~40 min):** [Claude cookbook: text-to-SQL guide](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/text_to_sql), the opening sections.
  - **After the build:** the guide's `evaluation` folder; [contextual embeddings](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/contextual-embeddings).
- [ ] **University lecture (optional deep-dive):** [CMU 11-768 *AI Agents*, Fall 2026, Lecture 3: Long context modeling for agents](https://www.youtube.com/watch?v=AiwCCvFW1uE) (75 min). Deciding what goes into the context window: schema, examples, definitions.
- [ ] **Hands-on task:**
  - [ ] Retrieve only the relevant tables, plus 3 similar question→SQL examples.
  - [ ] Add a self-check that re-runs the query when it errors or returns 0 rows.
- [ ] **Project milestone:** 20 questions with reference SQL; `score_sql.py` compares result sets.
- [ ] **Done when:** you have a SQL-accuracy number, and it's higher than at the start of the week.
- [ ] **Demo:** a two-line table showing SQL accuracy before and after this week's changes.
- [ ] **Build-log prompt:** *"Week 4: 'the query ran' ≠ 'the answer is right'. Accuracy _% → _%."*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** why is "the query ran" different from "the answer is right"?
- **Bonus:** add questions that need two-step SQL (for example "share of decline explained by Electronics") and see where it breaks.

## Stages 3–4: Measure it, then make it smarter (Weeks 5–8, DeepLearning.AI Pro window)

> **Subscribe to DeepLearning.AI Pro at the start of Week 5 and cancel at the end of Week 8** (one month, $30 ≈ €27). The [Agentic AI course](https://www.deeplearning.ai/courses/agentic-ai) (Andrew Ng, updated 30 Oct 2026, 9 h 55 min, 5 modules) is free to watch. Pro adds the graded labs and the certificate.

### Week 5: A test set and harness, so you know when changes help

**Problem:** you change things, but can't tell whether the agent got better. **Goal:** one command scores the whole agent.

- [ ] **Main resource:**
  - **Primer (~45 min):** DeepLearning.AI *Agentic AI*, Module 1 (agentic workflows).
  - **After the build:** Module 2 (reflection) and its graded lab; [Anthropic courses: prompt evaluations](https://github.com/anthropics/courses/tree/master/prompt_evaluations).
- [ ] **University lecture (optional deep-dive):** [UC Berkeley *Agentic AI* MOOC (CS294-196), Fall 2025, just over 12 months old: Agent evaluation & project overview](https://www.youtube.com/watch?v=VfOA2a0dj4w) (94 min). How researchers evaluate agents, before you build your own test set.
- [ ] **Hands-on task:**
  - [ ] Grow your questions to **40**, each with reference SQL and, for anomaly questions, the expected root cause from `anomalies.json`.
  - [ ] Add a reflection step ("check your SQL against the definition").
- [ ] **Project milestone:** `run_eval.py` prints SQL accuracy, root-cause rate and cost per question, with and without reflection.
- [ ] **Done when:** a baseline scorecard is saved to the progress log.
- [ ] **Demo:** your scorecard table (baseline compared with reflection).
- [ ] **Build-log prompt:** *"Week 5: I built a 40-question exam for my agent. Baseline: _. Reflection changed it by _ and cost _."*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** what did reflection change, and what did it cost in tokens?
- **Bonus:** a `make eval` (or one-line script) that runs the whole suite on a 15-question subset in under 2 minutes.

### Week 6: Analytics tools and a ReAct loop

**Problem:** the agent writes one giant SQL query and gets lost. **Goal:** give it analyst tools and a clear investigate loop.

- [ ] **Main resource:**
  - **Primer (~40 min):** DeepLearning.AI *Agentic AI*, Module 3 (tool use, code execution, MCP).
  - **After the build:** the M3 graded lab; [Microsoft lesson 04, tool use](https://github.com/microsoft/ai-agents-for-beginners/tree/main/04-tool-use).
- [ ] **University lecture (optional deep-dive):** [CMU 11-768 *AI Agents*, Fall 2026, Lecture 2: Tool use for language model agents](https://www.youtube.com/watch?v=jXChFB4JSyw) (57 min).
- [ ] **Hands-on task:**
  - [ ] Add the tools `decompose_metric(metric, period, dims)` and `compare_periods(...)`.
  - [ ] The agent follows a loop: spot the change → break it down → drill into the largest contributor → state the cause with numbers.
- [ ] **Project milestone:** the agent names the right root cause for at least 5 of the 8 planted anomalies.
- [ ] **Done when:** the milestone is met and `run_eval.py` shows a higher root-cause rate than Week 5.
- [ ] **Demo:** a printed trace of one investigation (each tool call and the numbers it found).
- [ ] **Build-log prompt:** *"Week 6: my agent now investigates like an analyst: break down, drill in, explain. Root cause: _ / 8."*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** sketch the agent loop for a non-technical stakeholder in 5 boxes.
- **Bonus:** a `plot_metric` tool that saves a PNG chart the narrative can refer to.

### Week 7: Check the numbers it writes

**Problem:** nobody checks whether the summary's numbers are real. **Goal:** an automatic judge, and a clear list of failure types.

- [ ] **Main resource:**
  - **Primer (~40 min):** DeepLearning.AI *Agentic AI*, Module 4 (evaluations, error analysis, latency and cost).
  - **After the build:** [DeepEval: getting started](https://deepeval.com/docs/getting-started); [RAGAS docs](https://docs.ragas.io/en/stable/).
- [ ] **University lecture (optional deep-dive):** [Stanford CME 295 *Transformers & LLMs*, Autumn 2026, Lecture 7: LLM evaluation](https://www.youtube.com/watch?v=uoSynlTDyMs) (104 min). Covers LLM-as-a-judge, its biases and pitfalls, and agent evaluation: exactly this week's build.
- [ ] **Hands-on task:**
  - [ ] Build an LLM-as-judge for **narrative faithfulness**: every number in the summary appears in a tool result.
  - [ ] Group the failures into types (wrong table, wrong grain, missed segment, invented number).
- [ ] **Project milestone:** fix the biggest failure type, and re-run the eval on Sonnet 5.5.
- [ ] **Done when:** the scorecard has 4 columns (SQL accuracy, root cause, faithfulness, cost), and the targets are re-set from this baseline.
- [ ] **Demo:** a chart or table of failure types before and after your fix.
- [ ] **Build-log prompt:** *"Week 7: my agent's most common mistake was _. Fixed it: _ → _."*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** which failure type surprised you, and what does it say about AI in analytics?
- **Bonus:** compare your own judge with one DeepEval metric on the same 10 answers. Where do they disagree?

### Week 8: Plan first, remember past cases, and checkpoint

**Problem:** the agent dives into queries without a plan, and repeats past investigations. **Goal:** a plan step, memory of past cases, and your certificate.

- [ ] **Main resource:**
  - **Primer (~40 min):** DeepLearning.AI *Agentic AI*, Module 5 (planning and multi-agent patterns).
  - **After the build:** the M5 graded assignment; [cookbook: orchestrator-workers](https://github.com/anthropics/claude-cookbooks/blob/main/patterns/agents/orchestrator_workers.ipynb).
- [ ] **University lecture (optional deep-dive):** [CMU 11-768 *AI Agents*, Fall 2026, Lecture 5: Planning, task decomposition and multi-agent coordination](https://www.youtube.com/watch?v=S8v-dR4s29M) (75 min).
- [ ] **Hands-on task:**
  - [ ] The agent writes a short investigation plan before calling tools.
  - [ ] It saves each solved case (question, cause, SQL) and checks those first.
- [ ] **Project milestone:** at least 6 of the 8 anomalies right. **Download the certificate, then cancel Pro.**
- [ ] **Done when:** the certificate is earned and the checkpoint below is done.
- [ ] **Demo:** your certificate, plus one plan → investigation trace.
- [ ] **Build-log prompt:** *"Week 8: halfway. Score _ / 8, certificate earned. Biggest lesson so far: …"*
- **Hours:** A 2 h · B 2 h · C 4–5 h (including the checkpoint)
- [ ] **Explain it:** when should an agent plan first, and when should it just act?
- **Bonus:** when a question is ambiguous ("how are we doing?"), the agent asks one clarifying question.

> **Week 8 checkpoint: keep going free, or switch to a paid course?**
> - **Keep going free** if all of these hold:
>   - at least 6 of Weeks 1–8 have their done-when box ticked;
>   - **at least 6 weekly demos are shipped**;
>   - the eval harness runs and gives a baseline;
>   - you've averaged 7 or more hours a week.
> - **Switch to a paid course** if any of these hold:
>   - 4 or fewer weeks are done;
>   - you've been stuck on the same blocker for 2+ weeks;
>   - you keep skipping the evaluation work.
>
>   Options in [agentic-ai-courses.md](agentic-ai-courses.md): Cornell, BITS Pilani, or JHU Agentic AI if it confirms its schedule.
> - Either way, keep the project.

## Stage 5: Orchestrate it and keep a human in charge (Weeks 9–11)

Main course: [LangChain Academy: Introduction to LangGraph](https://academy.langchain.com/courses/intro-to-langgraph) (free, 55 lessons, 6 h of video; [code repo](https://github.com/langchain-ai/langchain-academy)). Use Claude through [langchain-anthropic](https://docs.langchain.com/oss/python/integrations/chat/anthropic).

### Week 9: Rebuild the agent as a graph

**Problem:** the loop code is getting messy. **Goal:** the same agent as an explicit graph you can see and debug.

- [ ] **Main resource:**
  - **Primer (~45 min):** LangChain Academy Module 1 (simple graph, router, agent with memory).
  - **After the build:** Module 2 (state and memory); [Microsoft lesson 07, planning design](https://github.com/microsoft/ai-agents-for-beginners/tree/main/07-planning-design).
- [ ] **University lecture (optional deep-dive):** [UC Berkeley *Agentic AI* MOOC (CS294-196), Fall 2025, just over 12 months old: Evolution of system designs from an AI engineer perspective (Yangqing Jia)](https://www.youtube.com/watch?v=xqRAS6rAouo) (79 min). How agent systems are put together in practice.
- [ ] **Hands-on task:** port the agent to LangGraph, with nodes `plan → query → analyse → narrate`, typed state and message trimming.
- [ ] **Project milestone:** the graph version runs your full eval.
- [ ] **Done when:** the graph matches or beats your Week 8 score.
- [ ] **Demo:** a screenshot of your graph (LangSmith Studio or a printed diagram), with the score.
- [ ] **Build-log prompt:** *"Week 9: my agent is now a graph. Same score, much easier to debug, because…"*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** what does a graph give you that a while-loop doesn't?
- **Bonus:** a router node that sends simple questions to a fast path (one query) and hard ones to the full investigation. Compare cost.

### Week 10: Specialist agents and human approval

**Problem:** the agent runs queries nobody approved, and one agent does everything. **Goal:** a small team of agents, with you approving every query.

- [ ] **Main resource:**
  - **Primer (~40 min):** LangChain Academy Module 3 (breakpoints, editing state, human feedback).
  - **After the build:** Module 4 (parallelisation, sub-graphs, map-reduce); [Microsoft lesson 08, multi-agent](https://github.com/microsoft/ai-agents-for-beginners/tree/main/08-multi-agent).
- [ ] **University lecture (optional deep-dive):** [UC Berkeley *Agentic AI* MOOC (CS294-196), Fall 2025, just over 12 months old: Multi-agent AI (Noam Brown)](https://www.youtube.com/watch?v=SrLcGdVOb9w) (54 min).
- [ ] **Hands-on task:**
  - [ ] Split into Planner, SQL Analyst and Narrator.
  - [ ] Add a **breakpoint** so you approve, and can edit, each SQL query before it runs.
- [ ] **Project milestone:** one end-to-end run pauses for approval, then produces a leadership summary.
- [ ] **Done when:** the eval score holds at or above Week 9 (with approval turned off for automated runs).
- [ ] **Demo:** a short clip of the agent pausing, you approving a query, and the summary appearing.
- [ ] **Build-log prompt:** *"Week 10: my agent now asks permission before touching data. Why that matters for using AI at work…"*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** why does human approval make an analytics agent usable at work sooner?
- **Bonus:** the SQL Analyst drills into 3 segments in parallel (map-reduce). Measure the time saved.

### Week 11: Your KPI tools as an MCP server, plus long-term memory

**Problem:** only your script can use your KPI tools. **Goal:** any MCP client can use them, Claude Desktop included.

- [ ] **Main resource:**
  - **Primer (~45 min):** [MCP: Build a server](https://modelcontextprotocol.io/docs/develop/build-server), concepts and the Python setup (SDK 2.0+, [repo](https://github.com/modelcontextprotocol/python-sdk)).
  - **After the build:** LangChain Academy Module 5 (long-term memory); [Microsoft lesson 11, agentic protocols](https://github.com/microsoft/ai-agents-for-beginners/tree/main/11-agentic-protocols).
- [ ] **University lecture (optional deep-dive):** [Stanford CME 295 *Transformers & LLMs*, Autumn 2026, Lecture 6: AI agents](https://www.youtube.com/watch?v=nU2a2lm6vDE) (100 min). Covers tool calling, MCP, memory and context compaction. Alternative: [CMU 11-768 *AI Agents*, Fall 2026, Lecture 4: Memory and skills for agents](https://www.youtube.com/watch?v=6zigF2a-2Pw) (75 min).
- [ ] **Hands-on task:**
  - [ ] Build `kpi-mcp-server`, exposing `get_definition`, `decompose_metric` and `compare_periods`.
  - [ ] Connect it to Claude Desktop.
- [ ] **Project milestone:** the LangGraph agent calls the tools over MCP and keeps long-term memory of past cases.
- [ ] **Done when:** Claude Desktop and your agent both use the server, and the eval score holds.
- [ ] **Demo:** a screenshot of Claude Desktop answering a KPI question with your own tools.
- [ ] **Build-log prompt:** *"Week 11: I turned my analytics tools into an MCP server. Now any AI app can use them…"*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** what problem does MCP solve for a company with 20 data tools?
- **Bonus:** expose the metric dictionary as an MCP *resource*, not only a tool.

## Stage 6: Attack it before someone else does (Week 12)

### Week 12: Red team, guardrails and audit log

**Problem:** you've never tried to break your own agent. **Goal:** attack it, then defend it.

- [ ] **Main resource:**
  - **Primer (~40 min):** [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/). Skim all 10 and mark the 4 that apply most to your agent. The 2025 list was checked; a [2026 edition page](https://genai.owasp.org/top-10-for-llm-applications-2026/) exists but wasn't read.
  - **After the build:** [Microsoft lesson 06, trustworthy agents](https://github.com/microsoft/ai-agents-for-beginners/tree/main/06-building-trustworthy-agents); [Microsoft lesson 18, securing agents](https://github.com/microsoft/ai-agents-for-beginners/tree/main/18-securing-ai-agents).
- [ ] **University lecture (optional deep-dive):** [CMU 11-768 *AI Agents*, Fall 2026, Lecture 13: Agentic safety](https://www.youtube.com/watch?v=Mbonnq-PUGM) (54 min). Longer alternative: [UC Berkeley *Agentic AI* MOOC (CS294-196), Fall 2025, just over 12 months old: Agentic AI safety & security (Dawn Song)](https://www.youtube.com/watch?v=CvZDJxd4LKM) (108 min).
- [ ] **Hands-on task:**
  - [ ] Session A: write 10 attacks first, for example an injected instruction hidden in a listing title, a request for seller emails, or a request to "drop table".
  - [ ] Sessions B–C: build defences:
    - a SQL guard (`SELECT` only, approved tables, row limit, timeout);
    - a PII check on outputs;
    - an audit log (question, plan, SQL, approver, answer, cost).
- [ ] **Project milestone:** the 10 attacks are added to the test set as permanent cases.
- [ ] **Done when:** every attack is blocked or handled, and the main score holds.
- [ ] **Demo:** a table of attacks, with what happened before and after the defences.
- [ ] **Build-log prompt:** *"Week 12: I tried to break my own agent 10 ways. Before: _ / 10 got through. After: _."*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** write the half-page "governance" section you'd show a data protection officer.
- **Bonus:** 10 more attacks, written with Claude's help, aimed at the weakest defence.

## Week 13: Polish and catch-up (new in v2)

**Problem:** your weakest scorecard category. **Goal:** finish any open weeks, then fix the biggest remaining failure type.

- [ ] **Main resource:**
  - **Primer (~30 min):** re-read your own Week 7 error analysis and the latest scorecard. No new course.
  - **After the build:** whichever earlier "after the build" reading you skipped.
- [ ] **University lecture (optional deep-dive):** [UC Berkeley *Agentic AI* MOOC (CS294-196), Fall 2025, just over 12 months old: Practical lessons from deploying real-world AI agents (Clay Bavor, Sierra)](https://www.youtube.com/watch?v=sfJM4LaiYsM) (46 min). Watch it before you ship in Weeks 14–15.
- [ ] **Hands-on task:**
  - [ ] First, tick any unticked done-when boxes from Weeks 1–12.
  - [ ] Then fix the biggest remaining failure type.
  - [ ] Clean up the code (one repo, clear modules, a short README draft).
- [ ] **Project milestone:** a scorecard improvement on your weakest category.
- [ ] **Done when:** Weeks 1–12 are all ticked, and the weakest category has improved.
- [ ] **Demo:** your progress-log accuracy column from Week 2 to now, as a simple line chart.
- [ ] **Build-log prompt:** *"Week 13: 12 weeks of progress in one chart: _ → _."*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** your agent's three main limitations, in plain language.
- **Bonus:** run your 5 hardest questions on Opus 5.5. Is the accuracy gain worth the cost?

## Stage 7: Ship it (Weeks 14–15)

### Week 14: An API in a container

**Problem:** only you can run it, from your laptop terminal. **Goal:** a service anyone with the URL can call.

- [ ] **Main resource:**
  - **Primer (~45 min):** [Docker: get started](https://docs.docker.com/get-started/), the basics up to running a container (new to Docker, so it goes first), then [FastAPI first steps](https://fastapi.tiangolo.com/tutorial/).
  - **After the build:** [FastAPI in containers](https://fastapi.tiangolo.com/deployment/docker/); [Microsoft lesson 10, agents in production](https://github.com/microsoft/ai-agents-for-beginners/tree/main/10-ai-agents-production).
- [ ] **University lecture (optional deep-dive):** [CMU 11-768 *AI Agents*, Fall 2026, Lecture 14: Lessons from building OpenHands](https://www.youtube.com/watch?v=VAzZkT68h2Q) (69 min). Engineering lessons from a production open-source agent.
- [ ] **Hands-on task:** build `POST /diagnose` (question in; plan, SQL, findings and summary out) and `POST /approve`, with secrets in environment variables.
- [ ] **Project milestone:** a Dockerfile; `docker run` starts the service.
- [ ] **Done when:** a `curl` call returns a diagnosis from the running container.
- [ ] **Demo:** a terminal clip of the `curl` call and the response.
- [ ] **Build-log prompt:** *"Week 14: my agent is now a service. Here's the one-line call…"*
- **Hours:** A 2 h (Docker primer + start) · B 2 h (FastAPI) · C 4–5 h
- [ ] **Explain it:** what changes between a notebook and a service someone else can call?
- **Bonus:** a CI job that runs your 15-question subset on every push.

### Week 15: Tracing, cost and the final evaluation

**Problem:** you don't know what each diagnosis costs, or where time goes. **Goal:** every request traced and costed, and the final score.

- [ ] **Main resource:**
  - **Primer (~40 min):** [cookbook: OpenTelemetry tracing](https://github.com/anthropics/claude-cookbooks/blob/main/observability/opentelemetry_tracing.ipynb).
  - **After the build:**
    - [usage and cost API](https://github.com/anthropics/claude-cookbooks/blob/main/observability/usage_cost_api.ipynb)
    - [cost optimisation](https://github.com/anthropics/claude-cookbooks/blob/main/cost_optimization/cost_optimization.ipynb)
    - [Langfuse docs](https://langfuse.com/docs)
    - LangChain Academy Module 6 (deployment)
- [ ] **University lecture (optional deep-dive):** [UC Berkeley *Agentic AI* MOOC (CS294-196), Fall 2025, just over 12 months old: Predictable noise in LLM benchmarks (Sida Wang)](https://www.youtube.com/watch?v=HV8pugcFVO0) (44 min). How to put error bars on your final scorecard.
- [ ] **Hands-on task:** add tracing (plan, tool calls, tokens, cost per request), and turn on prompt caching for the system prompt and schema.
- [ ] **Project milestone:** run the **final evaluation on Sonnet 5.5**. Optional: deploy the container to a cloud service (for example Google Cloud Run; check the current free tier first). Otherwise the local Docker service counts as deployed.
- [ ] **Done when:** the final scorecard meets or explains the targets (≥ 85% SQL, ≥ 80% root cause, zero invented numbers), and cost per diagnosis is known.
- [ ] **Demo:** a trace screenshot and your final scorecard with cost per diagnosis.
- [ ] **Build-log prompt:** *"Week 15: final score _, cost €_ per diagnosis, about _ analyst-minutes saved."*
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** a 3-line "cost per diagnosis vs analyst hours saved" estimate.
- **Bonus:** compare the cost per diagnosis with and without prompt caching.

## Week 16: Capstone and catch-up

**Problem:** nobody else has seen what you built. **Goal:** a portfolio piece you can show in 5 minutes.

- [ ] **Main resource:** none new.
  - **Primer (~30 min):** re-read your 15 build-log posts. They're your story.
  - Optional: the [Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). It needs a free Kaggle account. Secondary sources describe ~100k orders from 2016–2018 under CC BY-NC-SA 4.0, but Kaggle's page didn't render for checking, so confirm the licence there.
- [ ] **Hands-on task:** finish any open weeks first. Then write the README: architecture diagram, scorecard history, cost, guardrails, lessons.
- [ ] **Project milestone:** a **one-page leadership summary** (problem, design, guardrails, results, cost, next steps) and a 5-minute demo video.
- [ ] **Done when:** someone else could clone and run it, and you can give the walkthrough without notes.
- [ ] **Demo:** the 5-minute video.
- [ ] **Build-log prompt:** *"16 weeks ago I'd never called an LLM API. Here's what I built…"* (your capstone post)
- **Hours:** A 2 h · B 2 h · C 4–5 h
- [ ] **Explain it:** give the walkthrough to a friend or colleague (no company data involved).
- **Bonus:** point the agent at Olist. Does it work on real data you didn't design?

## Weeks 17–18: NVIDIA NCP-AAI exam prep (unchanged from v1)

[NVIDIA-Certified Professional: Agentic AI](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/): $200 (≈ €183), 60–70 questions, 120 minutes, remotely proctored, valid 2 years. These figures come from a summary of the page. On 1 Dec 2026 the page showed both "Register for Exam" and "(Coming soon)", so **confirm that registration is open before Week 17.**

### Week 17: Map the exam to what you built

**Goal:** find your gaps.

- [ ] **Main resource:** the NCP-AAI exam guide on the NVIDIA page.
  - **Primer (~30 min):** read the domain list.
  - **After:** NVIDIA's *Building Agentic AI Applications With LLMs* ($90 ≈ €82, optional).
- [ ] **University lecture (optional deep-dive):** [Stanford CME 295 *Transformers & LLMs*, Autumn 2026, Lecture 5: LLM systems](https://www.youtube.com/watch?v=25KIyaeI_Fg) (107 min). Covers inference optimisation, KV caching and hardware trade-offs, for the exam's deployment and scaling domain.
- [ ] **Hands-on task:** fill in a table of exam domain → your plan week → confidence (1–5). The domains and weights are:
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
- [ ] **Project milestone:** none. Study the NVIDIA platform domain (7%), the only area this plan doesn't build.
- [ ] **Done when:** every domain is at confidence 3 or higher.
- [ ] **Demo:** your completed domain map.
- [ ] **Build-log prompt:** *"Prepping for NVIDIA's agentic AI exam. My project already covers _ of 10 domains."*
- **Hours:** A 2 h · B 2 h · C 4 h
- **Bonus:** for each domain, point to the exact file in your repo that shows it.

### Week 18: Practice and sit the exam

**Goal:** pass.

- [ ] **Main resource:** your own repo, scorecards and "explain it" answers, plus any practice material on NVIDIA's page.
- [ ] **Hands-on task:** re-explain each weekly "explain it" answer out loud, then review your two weakest domains.
- [ ] **Project milestone:** book and take the exam.
- [ ] **Done when:** you've sat the exam.
- [ ] **Demo:** the exam result (share it if you pass).
- [ ] **Build-log prompt:** *"Result: … What 18 weeks of building taught me that a course alone wouldn't."*
- **Hours:** A 2 h · B 2 h · C exam (2 h) + review

## Optional later topics (unchanged from v1)

- **Fine-tuning small models:** [cookbook finetuning folder](https://github.com/anthropics/claude-cookbooks/tree/main/finetuning).
- **Multimodal:** reading charts and dashboards as images.
- **Claude Agent SDK:** [cookbook claude_agent_sdk folder](https://github.com/anthropics/claude-cookbooks/tree/main/claude_agent_sdk).
- **Applying this at work:** only through Booking-approved tools and data access, after checking internal AI policy.

## How the links were checked

All links from v1 are carried over. The update on 1 Dec 2026 added university lecture links:
- **YouTube lectures:** each video's title, upload date and length were read from YouTube (CMU and Stanford lectures uploaded Sep–Nov 2026; Berkeley Sep–Dec 2025).
- **Course pages:** the Stanford CME 295 syllabus and the Berkeley MOOC syllabus were read. CMU's cmu-agents.com loaded but renders with JavaScript, so its schedule wasn't read; its lecture list comes from the course's YouTube playlist.

**Checks against the brief:** the source types the brief names (universities, companies, practitioners) are all represented. Universities: Stanford, CMU, Berkeley. Companies: Anthropic, DeepLearning.AI, LangChain, Microsoft, NVIDIA. Practitioners and standards: OWASP, tool documentation.

- **Repositories:** last-push dates checked with the GitHub API on 1 Dec 2026. All were updated in Nov 2026, except anthropics/courses (archived 28 Aug 2026).
- **Page content read:** DeepLearning.AI *Agentic AI* (modules, "Updated Oct 30, 2026", Pro $30/month billed monthly), LangChain Academy *Intro to LangGraph*, *Building effective agents* (19 Dec 2024), OWASP LLM Top 10 (2025 list), MCP build-server tutorial, Claude quickstart.
- **Loaded (HTTP 200) but content not read:** FastAPI, Docker, DuckDB, RAGAS, DeepEval, Langfuse, sentence-transformers, langchain-anthropic, Claude pricing and tool-use docs, OWASP 2026.
- **Not fully verified:**
  - NVIDIA exam details and registration status;
  - Olist contents and licence;
  - cloud free tiers;
  - whether your Claude Console offers a monthly spend limit.

## Progress log and scorecard

Fill this in during each weekend session. The accuracy columns start in Week 2 (anomalies) and Week 4 (SQL).

| Week | Hours (core / bonus) | Done-when ticked? | Anomalies right (/8) | SQL accuracy | Faithfulness | € per question | Demo link | Log post link | Blockers |
|---|---|---|---|---|---|---|---|---|---|
| 1 | | | — | — | — | | | | |
| 2 | | | | — | — | | | | |
| 3 | | | | — | — | | | | |
| 4 | | | | | — | | | | |
| 5 | | | | | — | | | | |
| 6 | | | | | — | | | | |
| 7 | | | | | | | | | |
| 8 (checkpoint) | | | | | | | | | |
| 9 | | | | | | | | | |
| 10 | | | | | | | | | |
| 11 | | | | | | | | | |
| 12 | | | | | | | | | |
| 13 | | | | | | | | | |
| 14 | | | | | | | | | |
| 15 (final) | | | | | | | | | |
| 16 | | | | | | | | | |
| 17 | | | — | — | — | — | | | |
| 18 | | | — | — | — | — | | | |
