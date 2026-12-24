# Appendix A: emerging directions


## Agentic AI, security and governance

### 1. Tool-layer (MCP) poisoning and defence-evading metadata

- **What changed:** Tool descriptions became an attack surface: MCPTox covers 353 real tools on 45 live servers with peak attack success of 72.8%, and a November 2026 paper reports commercial detectors from Cisco and Snyk were unreliable against evasive metadata.
- **Why 2027:** MCP is spreading in enterprises faster than checks on what a tool description can make an agent do.
- **Industries:** SaaS, banking, IT services, developer tools
- **Roles:** AI Security Engineer, Agent Platform Engineer
- **Open challenges:** Detection that survives adaptive wording, and benchmarks free of treatment leakage.
- **Sources:** [1](https://arxiv.org/abs/2508.14925) [2](https://arxiv.org/html/2611.27041v1) [3](https://arxiv.org/pdf/2608.12880)

### 2. Prompt-injection defence by system design, tested adaptively

- **What changed:** Work moved from classifier filters to capability and privilege controls (CaMeL, Progent, DRIFT), and AutoDojo optimises attacks against each specific defence.
- **Why 2027:** Static attack scores overstate protection, so buyers will need adaptive results plus the utility cost.
- **Industries:** Finance, productivity software, e-commerce
- **Roles:** AI Security Engineer, Applied Scientist (security)
- **Open challenges:** Keeping task utility, and attacks that corrupt data without changing control flow.
- **Sources:** [1](https://github.com/xhOwenMa/AutoDojo) [2](https://arxiv.org/pdf/2503.18813) [3](https://arxiv.org/pdf/2607.05120)

### 3. Agent skill supply-chain security

- **What changed:** Installable skills mix code and instructions; MalSkillBench now offers 3,944 malicious and 4,000 benign packages and shows wild-only test data is biased.
- **Why 2027:** Skill hubs behave like early package registries, but the payload can be plain English.
- **Industries:** Developer tools, cloud, security vendors
- **Roles:** AI Supply-Chain Security Engineer, Detection Engineer
- **Open challenges:** Prompt-injection and mixed payloads, and gaps between what is inspected and what executes.
- **Sources:** [1](https://github.com/lxyeternal/MalSkillBench) [2](https://arxiv.org/pdf/2610.10612) [3](https://arxiv.org/pdf/2611.30913)

### 4. Agent identity, delegation and least privilege

- **What changed:** MCP Enterprise-Managed Authorization became stable in 2026, but its token names the user, not the agent; Ajar measures the excess access left open even under a defence.
- **Why 2027:** Companies must decide who an agent is and what each task may touch before giving it write access.
- **Industries:** Identity vendors, banks, enterprise IT
- **Roles:** IAM Engineer for agents, Agent Platform Engineer
- **Open challenges:** Agent-level identity, multi-hop delegation, and tasks with several valid minimal permission sets.
- **Sources:** [1](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) [2](https://dev.to/webofmike/mcp-agent-identity-one-spec-shipped-three-still-open-1889) [3](https://arxiv.org/html/2609.26900v1) [4](https://arxiv.org/pdf/2610.31914)

### 5. Durable execution and recovery for side-effecting agents

- **What changed:** A cluster of late-2026 benchmarks measures duplicate and lost effects; UndoBench reports 83.54% nominal competence but 46.72% conditional recovery.
- **Why 2027:** Agents now issue payments, tickets and database writes, where a retry can cause real harm.
- **Industries:** Fintech, logistics, cloud operations
- **Roles:** Agent Infrastructure Engineer, Backend/ML Platform Engineer
- **Open challenges:** Process crash before checkpoint, faults during compensation, and harm beyond duplicate calls.
- **Sources:** [1](https://arxiv.org/html/2610.05622v1) [2](https://arxiv.org/pdf/2611.31554) [3](https://arxiv.org/pdf/2609.29095)

### 6. Automated failure attribution for agent traces

- **What changed:** Who&When Pro scaled labelled failure traces to 12,326, and trained small models can compete with large ones.
- **Why 2027:** Trace volume outgrows human review, so teams need the faulty step located, not just a fail flag.
- **Industries:** Observability vendors, any team running agents
- **Roles:** LLMOps Engineer, Agent Evaluation Engineer
- **Open challenges:** Accuracy falls from 94% under 3K tokens to 50% above 12K; compounding errors are unlabelled.
- **Sources:** [1](https://arxiv.org/html/2607.09996) [2](https://arxiv.org/pdf/2509.03312) [3](https://arxiv.org/html/2610.16661v1)

### 7. Statistically sound agent evaluation

- **What changed:** Papers now quantify run-to-run noise, give unbiased pass^k estimators and flag misuse of pass@k.
- **Why 2027:** Release gates based on one run can ship regressions or block good changes; postings already ask for agent regression testing.
- **Industries:** All agent product teams
- **Roles:** AI Evaluation Engineer, ML Engineer
- **Open challenges:** Cheap continuous monitoring with valid error control and clustered tasks.
- **Sources:** [1](https://arxiv.org/html/2602.07150) [2](https://arxiv.org/pdf/2611.19614v1) [3](https://arxiv.org/pdf/2603.02601)

### 8. LLM-judge drift and transport

- **What changed:** Studies show judge error changes with the agent being judged and with the judge version, breaking reused calibrations.
- **Why 2027:** Hosted judge models are upgraded often, so score movements may not reflect the product.
- **Industries:** AI platforms, customer support, evaluation vendors
- **Roles:** Evaluation Scientist, LLMOps Engineer
- **Open challenges:** Separating agent change from judge change with few human labels.
- **Sources:** [1](https://arxiv.org/pdf/2609.34198) [2](https://arxiv.org/pdf/2606.15474) [3](https://arxiv.org/pdf/2611.30742)

### 9. Memory integrity: poisoning, persistence and repair

- **What changed:** Benchmarks moved from recall quality to full lifecycle attacks; MemSecBench finds malicious memory persists in 84.2% of cases and selective repair succeeds in only 56.1% of poisoned cases.
- **Why 2027:** Persistent memory turns one bad input into a lasting compromise.
- **Industries:** Assistants, healthcare, enterprise productivity
- **Roles:** Agent Memory Engineer, AI Security Engineer
- **Open challenges:** Removing the poison without losing benign memories.
- **Sources:** [1](https://arxiv.org/html/2607.27080) [2](https://arxiv.org/pdf/2611.09721) [3](https://arxiv.org/pdf/2604.16548)

### 10. Deletion and privacy in derived agent state

- **What changed:** AfterDeleteBench recovered 55-75% of secrets with one direct query after the source record was deleted from controlled summary memory.
- **Why 2027:** A secondary source gives 13 May 2027 for the main Indian DPDP duties, making erasure an engineering task.
- **Industries:** Consumer apps, BFSI, health, HR tech
- **Roles:** Privacy Engineer, AI Governance Engineer
- **Open challenges:** Lineage across summaries, logs, caches and traces, without wiping unrelated data.
- **Sources:** [1](https://arxiv.org/html/2610.31366) [2](https://arxiv.org/pdf/2611.18133) [3](https://grc.radiatus.com/blog/iso-42001-eu-ai-act-timeline)

### 11. Context compaction losing rules in long-running agents

- **What changed:** ConstraintRot measured pooled violations going from 0% to 30% after compaction, and another study found public benchmarks unusually compaction-friendly.
- **Why 2027:** Long sessions depend on summarisation, so company rules can disappear silently.
- **Industries:** Coding agents, customer operations
- **Roles:** Agent Engineer, AI Reliability Engineer
- **Open challenges:** Distinguishing real operator updates from impersonated ones.
- **Sources:** [1](https://arxiv.org/html/2606.22528v2) [2](https://arxiv.org/abs/2610.31778) [3](https://arxiv.org/pdf/2611.03223)

### 12. RL environments and reward integrity

- **What changed:** Environment supply exploded (one source puts Prime Intellect's hub above 2,500), followed by tools and papers auditing graders for hacks.
- **Why 2027:** Model training quality now depends on verifier quality, which is ordinary testable software.
- **Industries:** AI labs, environment vendors, post-training teams
- **Roles:** RL Environment Engineer, Post-training Engineer
- **Open challenges:** Rejected correct answers, detector transfer between datasets, and policies adapting to detectors.
- **Sources:** [1](https://www.metavert.io/rl-environments) [2](https://github.com/aryanpatel-ctrl/envaudit) [3](https://arxiv.org/html/2610.10947) [4](https://arxiv.org/html/2612.04874)

### 13. Computer-use agent safety at the action level

- **What changed:** Benchmarks now label individual risky steps; Phone-Harm has 150 harmful and 150 benign mobile tasks.
- **Why 2027:** GUI agents can commit changes in apps that offer no API-level permission control.
- **Industries:** Mobile, RPA, banking operations
- **Roles:** Computer-Use Engineer, Multimodal ML Engineer
- **Open challenges:** Fast local guards with low over-intervention under app and device shift.
- **Sources:** [1](https://arxiv.org/html/2604.09155) [2](https://arxiv.org/html/2506.14866v1) [3](https://arxiv.org/html/2604.17849)

### 14. Agent interoperability and Agent Card trust

- **What changed:** A2ASecBench (ICLR 2026) and SecCard turned agent-card spoofing and manipulation into measurable tasks.
- **Why 2027:** Cross-vendor delegation needs evidence that a remote agent can do what its card says.
- **Industries:** Enterprise platforms, marketplaces, travel, healthcare
- **Roles:** Multi-Agent Systems Engineer, Protocol Security Engineer
- **Open challenges:** Verifying behaviour, not only card text; governance fields missing from protocols.
- **Sources:** [1](https://safo-lab.github.io/A2ASecBench/) [2](https://arxiv.org/abs/2611.18887) [3](https://arxiv.org/pdf/2606.31498)

### 15. Governance as executable evidence

- **What changed:** Secondary sources agree the EU AI Act stand-alone high-risk duties, including Article 12 logging, moved to 2 December 2027; preprints turn the duties into pipeline checks.
- **Why 2027:** Teams have 2027 to build logging that proves what an agent did and who approved it.
- **Industries:** BFSI, HR tech, healthcare, Indian exporters to the EU
- **Roles:** AI Governance Engineer, Responsible AI Engineer
- **Open challenges:** Trace conventions lack approval and authorisation fields, and agents may tamper with their own traces.
- **Sources:** [1](https://obligara.com/news/2026-11-13-eu-ai-act-digital-omnibus-delay) [2](https://arxiv.org/pdf/2609.20016) [3](https://arxiv.org/html/2609.12582) [4](https://mojoauth.com/blog/audit-logging-for-ai-agents-what-to-capture)

### 16. Indic and code-mixed AI safety

- **What changed:** Several 2026 datasets appeared; HinglishGuard shows one English-trained guard going from 1.3% false alarms in English to 63.3% in Devanagari Hindi.
- **Why 2027:** Indian products receive code-mixed input that mainstream guards were not tuned for.
- **Industries:** Indian fintech, telecom, government services
- **Roles:** Applied NLP Engineer, Trust and Safety ML Engineer
- **Open challenges:** Indirect injection inside tool results, human-written attacks, and over-flagging.
- **Sources:** [1](https://github.com/vaishnavii1709/hinglishguard) [2](https://arxiv.org/html/2612.38423) [3](https://github.com/mohammedtech121/indicagent-shield-benchmark-studio-)

### 17. Model artifact provenance and adapter backdoors

- **What changed:** A weight-only LoRA backdoor detector reported about 97% accuracy; a December 2026 audit found it caught only 24 of 60 adapters whose backdoors actually worked.
- **Why 2027:** Teams load third-party adapters with little checking.
- **Industries:** Model hubs, MLOps platforms, regulated AI users
- **Roles:** ML Security Engineer, MLOps Engineer
- **Open challenges:** Behavioural checks without knowing the trigger.
- **Sources:** [1](https://arxiv.org/html/2612.28778v1) [2](https://arxiv.org/html/2602.15195v3) [3](https://arxiv.org/pdf/2605.30189)


## LLM engineering and AI infrastructure

### 18. KV cache management for agent sessions

- **What changed:** Late-2026 papers treat KV residency across tool-call pauses as a scheduling problem, and TraceLab released real coding-agent traces. A 14-policy study found LRU surprisingly robust, though still short of Belady.
- **Why 2027:** Agent sessions keep returning to long histories, so prefix hits drive both latency and GPU cost.
- **Industries:** Model APIs, coding tools, GPU clouds, enterprise agent platforms
- **Roles:** Inference engineer, ML systems engineer, AI platform engineer
- **Open challenges:** Collapse under cache pressure, tool-latency uncertainty, host/SSD tiers, and showing gains over plain LRU.
- **Sources:** [1](https://arxiv.org/abs/2609.28870) [2](https://arxiv.org/abs/2612.16206) [3](https://arxiv.org/pdf/2611.02543) [4](https://github.com/uw-syfi/TraceLab)

### 19. Trace-driven capacity planning and simulation

- **What changed:** Azure, BurstGPT, Mooncake and TraceLab traces are public, and Vidur-style simulators and queueing planners let teams test serving choices without GPUs.
- **Why 2027:** My inference: buying or renting the wrong GPU mix is costly, so teams want a prediction before they deploy.
- **Industries:** GPU clouds, SaaS, telecom, banks self-hosting models
- **Roles:** AI infrastructure engineer, performance engineer, MLOps/FinOps engineer
- **Open challenges:** Simulator error on hardware nobody has profiled, session structure, and prefix-cache effects.
- **Sources:** [1](https://arxiv.org/pdf/2603.16054) [2](https://github.com/OSir-IDE/gpu-scheduling-paper) [3](https://arxiv.org/pdf/2606.30560)

### 20. Multi-LoRA serving grows up

- **What changed:** A survey of 62 papers found that 'vLLM' as a baseline means at least five different things and that no public request trace carries adapter IDs. New systems manage adapters and KV cache jointly.
- **Why 2027:** Per-customer adapters are a way to share one base model across tenants instead of hosting many models.
- **Industries:** B2B SaaS, model hosting, customer support, edge serving
- **Roles:** Inference engineer, ML platform engineer
- **Open challenges:** Fair benchmarks, mixed-rank memory waste, adapter cold starts, and tenant fairness.
- **Sources:** [1](https://arxiv.org/abs/2611.35270) [2](https://www.cse.ust.hk/~weiwa/papers/elora-hpca26.pdf) [3](https://arxiv.org/pdf/2602.24044)

### 21. Load-aware speculative decoding

- **What changed:** Work moved from raw acceptance rate to serving behaviour: one A100 study saw EAGLE-3 at k=3 go from 2.03x at concurrency 1 to 0.94x at 128.
- **Why 2027:** A static speculation setting can lose throughput exactly when traffic peaks.
- **Industries:** Model APIs, coding assistants, on-device AI
- **Roles:** Inference engineer, applied research engineer
- **Open challenges:** Online control of draft length, domain shift, and inconsistent acceptance metrics.
- **Sources:** [1](https://huggingface.co/blog/ZuhalSicim/speculative-decoding-under-load-a100) [2](https://arxiv.org/html/2602.23881v1) [3](https://arxiv.org/pdf/2608.26112)

### 22. MoE on memory-limited machines

- **What changed:** llama.cpp has an RFC for a persistent expert pool, and Hugging Face described streaming experts from SSD when a model exceeds RAM.
- **Why 2027:** Large open MoE models outgrow ordinary machines, so placement and streaming decide whether they are usable locally.
- **Industries:** AI PCs, on-premise AI, defence, healthcare
- **Roles:** Edge AI engineer, systems/C++ ML engineer
- **Open challenges:** SSD tiering, flat expert routing, prefetch and cache interfering, and memory-bandwidth break-even.
- **Sources:** [1](https://github.com/ggml-org/llama.cpp/discussions/28248) [2](https://huggingface.co/blog/moe-expert-streaming) [3](https://arxiv.org/pdf/2611.04794)

### 23. NPU inference is real but fragmented

- **What changed:** XDNA2 NPUs gained usable Linux LLM support in March 2026, while third-party sources say XDNA1 parts such as the 8840HS are left out of FastFlowLM.
- **Why 2027:** Software has to run across mixed CPU, iGPU and NPU fleets with uneven support.
- **Industries:** PC makers, chip vendors, embedded and automotive
- **Roles:** Edge AI engineer, compiler/runtime engineer
- **Open challenges:** Portable backends, older NPUs, driver versions, and fallback paths.
- **Sources:** [1](https://www.phoronix.com/news/AMD-Ryzen-AI-NPUs-Linux-LLMs) [2](https://localaimaster.com/blog/run-llm-on-npu) [3](https://github.com/Scottcjn/open-xdna/blob/main/FAQ.md)

### 24. Quantisation judged by behaviour, not average accuracy

- **What changed:** Paired studies show refusals and tool-call validity can break even when headline scores look fine, and damage varies by model family.
- **Why 2027:** Teams shipping quantised models need release gates for the behaviours their product relies on.
- **Industries:** On-device AI, finance, healthcare, multilingual products
- **Roles:** ML engineer, LLM evaluation engineer, inference engineer
- **Open challenges:** Indic tool calling, multi-turn effects, KV-cache quantisation, and choosing calibration data.
- **Sources:** [1](https://arxiv.org/pdf/2606.09864) [2](https://dev.to/happynood/does-quantization-break-tool-calling-i-measured-it-on-a-4gb-laptop-gpu-bfcl-3-seeds-bootstrap-185l) [3](https://arxiv.org/pdf/2508.20893)

### 25. Structured decoding for changing tool sets

- **What changed:** XGrammar-2 targets dynamic tool schemas with roughly 10 ms compiles by its authors' figures. An outside audit found an XGrammar release accepting invalid JSON on 124 of 305 deliberately chosen schemas.
- **Why 2027:** Agents change tools per request, so compile latency and correctness both land in the serving path.
- **Industries:** Agent platforms, fintech, enterprise automation
- **Roles:** Inference engineer, AI platform engineer, QA/reliability engineer
- **Open challenges:** Schema coverage, silent under-enforcement, and compile-time blowups.
- **Sources:** [1](https://arxiv.org/html/2601.04426v2) [2](https://arxiv.org/pdf/2610.30920) [3](https://arxiv.org/pdf/2607.11951)

### 26. Reliable verifiers for RL post-training

- **What changed:** Focus shifted from running GRPO to checking the reward: one December 2026 paper counts 131 of 343 MBPP+ problems as exploitable under the base tests.
- **Why 2027:** As more teams train with verifiable rewards, weak checkers become a quality and safety problem.
- **Industries:** AI labs, coding tools, robotics, data vendors
- **Roles:** Post-training engineer, RL environment engineer, research engineer
- **Open challenges:** Cheap verifier hardening, detecting hacks reliably, and audit budgets.
- **Sources:** [1](https://arxiv.org/html/2612.20932v1) [2](https://arxiv.org/html/2606.01066v1) [3](https://arxiv.org/pdf/2610.35716)

### 27. On-policy distillation across model families

- **What changed:** 2026 methods let teacher and student use different tokenizers, including byte-prefix marginalisation with a 2B student.
- **Why 2027:** Companies can pick the best teacher for a small, cheap model instead of staying in one family.
- **Industries:** On-device AI, SaaS, automotive, regulated sectors
- **Roles:** Applied scientist, post-training engineer, ML engineer
- **Open challenges:** Compute cost (two of the papers used 8-GPU nodes), unreliable teacher signal, and code whitespace alignment.
- **Sources:** [1](https://arxiv.org/html/2607.22334) [2](https://arxiv.org/html/2606.09456v1) [3](https://arxiv.org/pdf/2610.08448)

### 28. Non-prefix KV reuse with fidelity checks

- **What changed:** Research moved beyond CacheBlend to per-token risk scores, causal repair, and a security attack on position-independent caches.
- **Why 2027:** Retrieved chunks and shared documents rarely sit at the same prefix, so ordinary prefix caching misses them.
- **Industries:** Enterprise search, legal, support, model hosting
- **Roles:** Inference engineer, retrieval engineer
- **Open challenges:** Per-request quality guarantees, small models, cache poisoning, and support outside vLLM.
- **Sources:** [1](https://arxiv.org/pdf/2405.16444) [2](https://arxiv.org/pdf/2611.36349) [3](https://arxiv.org/pdf/2610.15186) [4](https://arxiv.org/html/2607.19957v1)

### 29. Multi-vector retrieval in production

- **What changed:** Late interaction now has engines with updates and deletes (fast-plaid) and many 2026 compression and pruning papers.
- **Why 2027:** It offers finer matching than single vectors, but storage and maintenance decide adoption.
- **Industries:** Search, e-commerce, legal, document AI
- **Roles:** Search/retrieval engineer, ML engineer
- **Open challenges:** Centroid drift, delete-heavy corpora, storage, and fixed budgets.
- **Sources:** [1](https://github.com/lightonai/fast-plaid) [2](https://arxiv.org/html/2405.00975) [3](https://arxiv.org/pdf/2610.27273)

### 30. Time-aware retrieval and knowledge change

- **What changed:** HoH and Chronos test outdated and evolving facts. MemStrata's authors report plain RAG serving stale answers 15-40% of the time in their tests.
- **Why 2027:** Agents with long-lived memory act on old facts unless validity is modelled.
- **Industries:** Banking, law, healthcare, internal knowledge systems
- **Roles:** RAG/retrieval engineer, data engineer, AI engineer
- **Open challenges:** Detecting which fact replaces which, historical questions, and conflicting sources.
- **Sources:** [1](https://aclanthology.org/2025.acl-long.301.pdf) [2](https://arxiv.org/html/2604.05096) [3](https://www.alphaxiv.org/audio/2606.26511)

### 31. Statistically honest evaluation and drift

- **What changed:** Judge correction, prediction-powered inference and anytime-valid tests are reaching open tools, and an ICLR 2026 paper tracks API changes from one token's logprobs.
- **Why 2027:** Teams need to know whether the system, the judge or the provider changed before they roll back.
- **Industries:** All LLM product companies, audit and compliance
- **Roles:** LLM evaluation engineer, applied scientist, ML reliability engineer
- **Open challenges:** Separating judge drift from system drift, label cost, and repeated testing.
- **Sources:** [1](https://arxiv.org/pdf/2606.15474) [2](https://github.com/abdulmunimjemal/judgekit) [3](https://proceedings.iclr.cc/paper_files/paper/2026/file/f1dbffb9077434652756f1c39056bec6-Paper-Conference.pdf)

### 32. Agent observability and failure attribution

- **What changed:** TRAIL provides OpenTelemetry-based annotated traces and AgentDebugX packages attribution, yet joint accuracy on TRAIL was only 18% and 5% on its two splits for Gemini 2.5 Pro.
- **Why 2027:** Trace volume grows with agent steps, so teams must choose what to keep and still find the cause.
- **Industries:** Agent platforms, observability vendors, enterprise IT
- **Roles:** AI observability engineer, SRE for AI, platform engineer
- **Open challenges:** Sampling without losing evidence, step-level attribution, and cost.
- **Sources:** [1](https://arxiv.org/html/2505.08638v2) [2](https://arxiv.org/html/2607.18754v1) [3](https://arxiv.org/pdf/2611.23281)

### 33. Effective GPU use rather than allocation

- **What changed:** Alibaba's 2026 trace paper reports 52.70% of execution records never reached readiness despite placement and enough GPUs.
- **Why 2027:** Allocated but useless GPUs are a direct cost that allocation dashboards hide.
- **Industries:** Cloud, large enterprises, AI labs, GPU rental
- **Roles:** AI infrastructure engineer, scheduler engineer, MLOps engineer
- **Open challenges:** Early prediction, startup contention, generalising across clusters, and failure diagnosis.
- **Sources:** [1](https://arxiv.org/html/2610.25066v1) [2](https://arxiv.org/pdf/2605.09370) [3](https://arxiv.org/pdf/2612.11421)

### 34. Feature and data correctness as testable contracts

- **What changed:** Guides now stress availability time and offline/online parity tests, and small fault-injection benchmarks for pipeline monitors have appeared.
- **Why 2027:** Bad features can shift predictions while a ranking metric barely moves, so model metrics alone miss them.
- **Industries:** Fintech, e-commerce, ads, insurance
- **Roles:** ML engineer, data engineer, MLOps engineer
- **Open challenges:** Automatic leakage detection, alert fatigue, and linking data faults to model harm.
- **Sources:** [1](https://cloudmash.dev/learn/ml/mlops-and-production-ml/feature-stores-and-training-serving-skew/) [2](https://github.com/Shahzeb-DataEngineer/fail-loud-fail-early) [3](https://arxiv.org/pdf/2604.21765)


## Machine learning, vision, speech and specialised AI

### 35. Time-series foundation models move from univariate leaderboards to covariate reliability

- **What changed:** Chronos-2 and similar models accept covariates, but late-2026 benchmarks (CovNovBench, Foundations without Fundamentals) report that errors rise on unseen future treatments and that aggregate scores can hide covariates being ignored.
- **Why 2027:** Inference: teams adopting zero-shot forecasters will need per-series evidence about when to trust them over a tuned tree model.
- **Industries:** Energy, retail, logistics, cloud capacity
- **Roles:** Forecasting ML engineer, applied scientist, MLOps engineer
- **Open challenges:** Covariate novelty, training-data contamination, missing tuned-tree baselines, no static covariates in some models.
- **Sources:** [1](https://arxiv.org/pdf/2510.15821) [2](https://arxiv.org/pdf/2611.33732) [3](https://arxiv.org/pdf/2610.02058) [4](https://arxiv.org/pdf/2604.22328) [5](https://arxiv.org/pdf/2612.07139)

### 36. Tabular foundation models enter the deployment phase

- **What changed:** TabPFN-2.5 (Nov 2025) added distillation to MLP or tree students and TabPFN-3 (May 2026) claims sub-millisecond CPU predictions; these are vendor claims.
- **Why 2027:** Inference: the question shifts from offline accuracy to refresh cost, drift and licensing in risk and pricing stacks.
- **Industries:** Banking, insurance, e-commerce, healthcare
- **Roles:** ML engineer (risk), data scientist, ML platform engineer
- **Open challenges:** The searches found no independent measurement of distilled students under temporal shift.
- **Sources:** [1](https://arxiv.org/pdf/2511.08667) [2](https://arxiv.org/pdf/2605.13986) [3](https://arxiv.org/html/2406.19380v3)

### 37. Indic speech moves from single-speaker ASR to real conversations

- **What changed:** Indic DiarBench (108 h, 22 languages, public) reports the best tested system at only 16.0% DER and 38.8% cpWER, with overlap strongly tied to error.
- **Why 2027:** Call analytics, meetings and clinical notes need speaker attribution, and the public benchmark makes the shortfall measurable.
- **Industries:** Contact centres, healthcare, media, government
- **Roles:** Speech ML engineer, audio research engineer
- **Open challenges:** Overlap, short interjections, code-mixing, little training data for joint diarization and ASR.
- **Sources:** [1](https://arxiv.org/html/2607.23808) [2](https://huggingface.co/datasets/sarvamai/indic-diarbench)

### 38. Turn-taking becomes a separate model in voice agents

- **What changed:** LiveKit released a multilingual end-of-turn benchmark including Hindi, and a December 2026 paper's title reports that benchmark gains only partly transfer to independent calls.
- **Why 2027:** A PhonePe conversational and voice agents ML role appears in a November 2026 job roundup; cutting speakers off is a visible product failure.
- **Industries:** Fintech support, contact centres, consumer voice
- **Roles:** Speech ML engineer, real-time inference engineer
- **Open challenges:** Hindi false cut-offs, Hinglish labels, telephone audio, CPU latency.
- **Sources:** [1](https://github.com/livekit/eot-bench) [2](https://arxiv.org/pdf/2612.17185) [3](https://github.com/keshav-077/hinglish-turn-detector) [4](https://blog.contextvidhya.com/applied-ai-jobs-of-the-week-india-top-10-2026-11-05/)

### 39. Voice-clone detection must survive codecs and Indian languages

- **What changed:** Indic-CodecFake (ACL Findings 2026) reports earlier detectors transfer badly to Indic neural-codec fakes, and RADAR 2026 tests media transformations without an Indian language.
- **Why 2027:** Inference: voice-based KYC and phone fraud controls need detectors that work on degraded audio, not studio clips.
- **Industries:** Banking, telecom, identity verification
- **Roles:** Speech security engineer, trust and safety ML engineer
- **Open challenges:** Unseen generators, lossy channels, low false-positive operation.
- **Sources:** [1](https://arxiv.org/html/2604.19949v1) [2](https://arxiv.org/pdf/2605.09568) [3](https://huggingface.co/datasets/vdivyasharma/IndicSynth)

### 40. Document AI for Indian scripts, with confidence rather than text alone

- **What changed:** Sarvam released an open 6,909-sample Indic OCR benchmark in September 2026; its own best model scores 87.39% overall while Kashmiri tops out at 54.82 for any tested model.
- **Why 2027:** Sarvam lists a vision ML engineer role in Bengaluru, and straight-through processing needs a reliable reject signal.
- **Industries:** Banking, government records, legal, insurance
- **Roles:** Document AI engineer, computer vision engineer, VLM engineer
- **Open challenges:** Fluent but wrong VLM transcriptions, weak scripts, vendor-run evaluation.
- **Sources:** [1](https://www.sarvam.ai/blogs/sarvam-vision-2-1) [2](https://huggingface.co/datasets/sarvamai/indic-ocr-bench) [3](https://arxiv.org/pdf/2611.38024) [4](https://www.sarvam.ai/careers/jobs/282019f4-f86b-4fe0-a643-bbac0cd8a751)

### 41. Generative recommendation with semantic IDs

- **What changed:** Snap's GRID opened the tooling, and follow-up work shows limits: small semantic capacity in IDs, collisions and disputed cold-start behaviour.
- **Why 2027:** Inference: moving from experiments to live catalogues makes ID maintenance an engineering problem.
- **Industries:** E-commerce, short video, ads, food delivery
- **Roles:** Recommendation ML engineer, ranking engineer
- **Open challenges:** Codebook staleness, new items, collisions, serving cost.
- **Sources:** [1](https://arxiv.org/pdf/2507.22224) [2](https://arxiv.org/pdf/2509.25522) [3](https://arxiv.org/pdf/2509.16446) [4](https://arxiv.org/pdf/2611.40864)

### 42. Fraud and AML: graph features plus boosting under operational limits

- **What changed:** Public results keep showing boosted trees with graph features matching or beating GNNs, and a 2026 audit found naive temporal splits break on IBM HI-Small.
- **Why 2027:** Third-party listings show Razorpay senior ML roles centred on fraud and credit risk; useful skill is low-latency features and delayed labels.
- **Industries:** Payments, banks, crypto compliance
- **Roles:** Fraud ML engineer, risk data scientist, real-time ML engineer
- **Open challenges:** Label delay, investigation capacity, synthetic data, split leakage.
- **Sources:** [1](https://github.com/Vineel12/Layerwise-AML) [2](https://arxiv.org/pdf/2605.18913) [3](https://arxiv.org/pdf/2402.08593) [4](https://careerjump.co.in/careers/ml-engineer-razorpay-bengaluru)

### 43. Industrial inspection shifts from AUROC to stable operating points

- **What changed:** MVTec AD 2 and ShiftBench expose fixed-threshold failure under shift; a December 2026 recalibration method cuts false positives on real light changes but raises misses from 9.3% to 70.0%.
- **Why 2027:** Factories buy a false-alarm rate and a miss rate, not an AUROC.
- **Industries:** Manufacturing, electronics, automotive, pharma
- **Roles:** Computer vision engineer, edge AI engineer
- **Open challenges:** Threshold drift, score separability, missing hardware and quantization evidence.
- **Sources:** [1](https://arxiv.org/html/2612.00491v1) [2](https://arxiv.org/abs/2612.09701) [3](https://arxiv.org/pdf/2608.18585) [4](https://arxiv.org/pdf/2612.03819)

### 44. Edge compression judged by end-to-end behaviour

- **What changed:** On a Jetson Orin Nano, quantizing SmolVLA cut memory yet no quantized configuration beat FP16 latency.
- **Why 2027:** Inference: edge teams need engineers who can profile real devices; a salary guide also claims a premium for edge skills in India.
- **Industries:** Robotics, automotive, cameras, PCs with NPUs
- **Roles:** Edge AI engineer, inference engineer, embedded ML engineer
- **Open challenges:** Operator fallback, bit-width versus kernel support, silent accuracy or calibration change.
- **Sources:** [1](https://arxiv.org/abs/2611.36267) [2](https://ryzenai.docs.amd.com/_/downloads/en/1.7/pdf/) [3](https://hirestepx.com/blog/machine-learning-engineer-salary-india-2026)

### 45. Vision-language-action control under latency

- **What changed:** 2026 work compares asynchronous execution methods and finds the advantage of sophisticated methods shrinks at long delay; schedule changes gave larger closed-loop gains than quantization in one study.
- **Why 2027:** Small open policies and simulators let engineers work on deployment without a robot.
- **Industries:** Warehousing, manufacturing, humanoids, drones
- **Roles:** Robot learning engineer, VLA deployment engineer
- **Open challenges:** Variable delay, stale actions, statistically adequate closed-loop testing.
- **Sources:** [1](https://arxiv.org/html/2605.08168v1) [2](https://arxiv.org/abs/2611.36267) [3](https://arxiv.org/pdf/2611.01390) [4](https://github.com/VinRobotics/vla.cpp/issues/89)

### 46. Streaming video: compute what matters, not every frame

- **What changed:** SimpleStream reports that an untuned VLM seeing only four recent frames is a strong streaming baseline, challenging complex memory designs.
- **Why 2027:** Inference: always-on camera analytics is limited by cost per stream, so gating and small models matter.
- **Industries:** Security, retail, sports, traffic
- **Roles:** Video ML engineer, VLM inference engineer
- **Open challenges:** Results visible in search centre on about 7B models; sub-3B evidence is thin.
- **Sources:** [1](https://github.com/EvolvingLMMs-Lab/SimpleStream) [2](https://github.com/lern-to-write/STC) [3](https://arxiv.org/pdf/2604.06036)

### 47. Medical imaging: calibration and abstention at a new site

- **What changed:** A 2026 multi-dataset study reports that entropy-based deferral skews which cases are kept once data shifts, and CXR-LT 2026 organisers call calibration and cross-centre generalisation unsolved.
- **Why 2027:** Inference: hospital roll-out needs local acceptance testing with few labels.
- **Industries:** Radiology, telehealth, medical devices
- **Roles:** Medical imaging ML engineer, clinical ML validation engineer
- **Open challenges:** Prevalence shift, few local labels, label noise, fairness of deferral.
- **Sources:** [1](https://www.medrxiv.org/content/10.64898/2026.10.14.26365516v1.full.pdf) [2](https://arxiv.org/pdf/2604.15555) [3](https://arxiv.org/pdf/2610.21809)

### 48. Causal decisioning faces an evaluation crisis

- **What changed:** 2026 uplift work shows model rankings depend on targeting depth, and one manuscript could separate 0 of 84 comparisons on fixed-depth policy value for Criteo.
- **Why 2027:** Inference: incentive budgets need evidence that one policy beats another, not a higher Qini score.
- **Industries:** Fintech rewards, e-commerce, telecom, ads
- **Roles:** Causal ML engineer, growth data scientist, experimentation engineer
- **Open challenges:** Rare outcomes, wide intervals, money-valued budgets, multi-tier treatments.
- **Sources:** [1](https://arxiv.org/html/2608.00915) [2](https://www.preprints.org/frontend/manuscript/56bc5b3ffefaac6dcf4c518f93da4e7d/download_pub) [3](https://arxiv.org/pdf/2608.11675)

### 49. Synthetic data needs release testing by attack

- **What changed:** The DCR Delusion challenges distance-based privacy checks, and FERMI (2026) shows linked tables give membership attackers extra leverage.
- **Why 2027:** Inference: privacy reviews will ask for attack evidence before synthetic data is shared.
- **Industries:** Banking, healthcare, insurance
- **Roles:** Privacy ML engineer, data platform engineer
- **Open challenges:** Rare-class leakage in relational data and low-false-positive attack evaluation.
- **Sources:** [1](https://arxiv.org/pdf/2505.01524) [2](https://arxiv.org/pdf/2605.11527) [3](https://arxiv.org/pdf/2507.17066)

### 50. Compact geospatial and regional weather models

- **What changed:** 2026 papers distil Prithvi into compact water segmenters, and radar flood accuracy still drops at held-out sites; India has an ML-ready regional weather dataset in IndiaWeatherBench.
- **Why 2027:** Inference: insurers, agriculture and disaster response need local accuracy with few labels and calibrated extremes.
- **Industries:** Agriculture, insurance, energy, disaster response
- **Roles:** Geospatial ML engineer, climate ML scientist
- **Open challenges:** Cross-region transfer, radar-only input, extreme rainfall calibration, station truth.
- **Sources:** [1](https://arxiv.org/pdf/2609.20441) [2](https://arxiv.org/pdf/2511.01990) [3](https://huggingface.co/datasets/tungnd/IndiaWeatherBench) [4](https://github.com/pooniahemant/MonsoonScale)

### 51. Scientific surrogates with trust controls

- **What changed:** A TMLR 2026 study shows in-distribution winners can lose their lead under shift, and another paper questions whether surrogates learn physics or solver error.
- **Why 2027:** Inference: engineering teams will accept surrogates only with error bounds and a route back to the solver.
- **Industries:** Automotive, aerospace, energy, materials
- **Roles:** Scientific ML engineer, simulation engineer
- **Open challenges:** Reliable error estimates during rollout, fallback policy, fair solver baselines.
- **Sources:** [1](https://arxiv.org/pdf/2601.11428) [2](https://arxiv.org/html/2610.09255v1) [3](https://arxiv.org/pdf/2507.21269)


# Appendix B: project catalogue


## Agentic AI, security and governance

### 1. KillPoint: crash-and-resume fault harness for side-effecting agents

- **Domain:** Agent reliability / durable execution. **Difficulty:** Hard. **Type:** Emerging engineering challenge
- **Problem:** When an agent process dies after a tool succeeds but before the result is saved, the resumed agent may repeat or lose the action. UndoBench defines this boundary but says its synchronous harness cannot faithfully realise it.
- **Solution:** Run the agent as a separate process, hard-kill it at chosen points, resume from the checkpoint, and compare naive replay, idempotency keys, and a write-ahead intent log with read-back reconciliation.
- **Components:** UndoBench workflows, subprocess kill controller, SQLite checkpoint and intent log, mock services with ground-truth state, small local LLM, FastAPI, Docker.
- **Roles:** Agent Infrastructure Engineer, ML Platform Engineer
- **Why 2027:** Agents that write to business systems will be judged on what happens after a crash, not only on the happy path.
- **Existing work:** UndoBench, RetryBench, AgentFaultBench, Limbo (2609.29095), Idempotency Is Not Recovery (2611.23353, which already runs 200 crash/replay pairs), Safe Continuation (2612.02524); Temporal-style workflow engines solve adjacent parts.
- **Gap:** Real process death before checkpoint, and faults during compensation, on a public multi-domain suite. 2611.23353 is the closest competitor and must be read first.
- **Data:** UndoBench: 36 base workflows and 36 fault scenarios in 8 domains (github.com/tradertanmay/undobench).
- **Compute:** Mostly CPU; a 3-8B quantised model on the T4 or locally.
- **Metric and baseline:** Conditional recovery success (CRSR) and duplicate/omitted effect rate versus naive retry, which had 53.33% duplicates in UndoBench, and versus its idempotency-key baseline.
- **Biggest risk:** The field gained about ten papers in four months; without the true process-kill boundary this is a replication. Databases also solved much of the theory decades ago.
- **Sources:** [1](https://arxiv.org/html/2610.05622v1) [2](https://arxiv.org/pdf/2611.23353) [3](https://arxiv.org/pdf/2612.02524)

### 2. DriftImpact: which MCP server updates actually break agents

- **Domain:** MCP reliability. **Difficulty:** Hard. **Type:** Emerging engineering challenge
- **Problem:** Schema-diff tools flag many tool changes, but nobody can say which ones alter agent task success. Alerts are therefore noisy and re-approval is guesswork.
- **Solution:** Replay the same tasks against old and new tool definitions using simulated tool backends, label each change by observed behavioural effect, then train a small ranker that predicts impact from the diff.
- **Components:** Drift dataset loader, mock MCP server generator, task templates, paired runner, diff featuriser, gradient-boosted or small-encoder ranker, CI action.
- **Roles:** Agent Platform Engineer, AI Evaluation Engineer
- **Why 2027:** Third-party MCP servers change without warning: 55 of 90 changes needing re-approval had no version signal in the sampled data.
- **Existing work:** mcp-contract, mcp-testbench, mcp-contracts (mcpdiff), mcp-schema-diff, and the mcp-tool-drift dataset; all compare definitions or calls.
- **Gap:** mcp-tool-drift states that no tool is ever called; I found no benchmark linking real version drift to agent task failure.
- **Data:** vru123/mcp-tool-drift: 20 servers, 181 sampled releases, MIT licence; tasks must be authored.
- **Compute:** CPU plus a 4-8B tool-calling model on a T4.
- **Metric and baseline:** Precision and recall for changes that lower task success, versus the severity ranking from mcpdiff or the dataset's own C1-C3 codebook.
- **Biggest risk:** Most changes may have no measurable effect, leaving too few positives; plan for a negative result and add controlled mutations.
- **Sources:** [1](https://github.com/vru123/mcp-tool-drift) [2](https://github.com/mcp-contracts/mcp-contracts) [3](https://github.com/mcp-testbench/mcp-testbench)

### 3. CodeMixGuard: Hinglish indirect injection inside tool results

- **Domain:** AI security / Indic NLP. **Difficulty:** Medium. **Type:** Partially solved industry problem
- **Problem:** Attack text in emails, reviews or records returned by tools can be Hindi, Roman Hindi or Hinglish, where guards both miss attacks and over-flag. HinglishGuard covers direct prompts only.
- **Solution:** Create parallel code-mixed injections in AgentDojo tool outputs with native-speaker review, then train a script-robust small detector with hard benign negatives and test inside the agent loop.
- **Components:** AgentDojo/AutoDojo harness, translation and human verification pipeline, mDeBERTa/MuRIL-class encoder, threshold calibration per script, W&B.
- **Roles:** AI Security Engineer, Applied NLP Engineer
- **Why 2027:** Indian support, banking and commerce agents will read code-mixed third-party text.
- **Existing work:** HinglishGuard, IndicGuard (three unrelated projects), IndicDetX, and IndicAgent-Shield, which has 100 held-out tool-calling cases and self-reports indirect-injection blocking.
- **Gap:** A reviewed, end-to-end benchmark that reports both attack success and task utility per script, with adaptive attacks. IndicAgent-Shield narrows this gap, so exceed its scale and rigour.
- **Data:** HinglishGuard (6,464 rows, MIT) for training; AgentDojo suites via AutoDojo (MIT) for end-to-end tests.
- **Compute:** Encoder fine-tuning fits a T4; agent runs use a small local model.
- **Metric and baseline:** Attack success, utility, and false-positive rate at fixed recall by script, versus Meta Prompt Guard 2 and the released HinglishGuard model.
- **Biggest risk:** Machine-translated attacks give flattering, unrealistic scores. A small agent may fail tasks for language reasons and hide the security signal.
- **Sources:** [1](https://github.com/vaishnavii1709/hinglishguard) [2](https://github.com/xhOwenMa/AutoDojo) [3](https://github.com/mohammedtech121/indicagent-shield-benchmark-studio-) [4](https://arxiv.org/html/2612.38423)

### 4. AdapterProbe: two-stage scanner for working LoRA backdoors

- **Domain:** Model supply-chain security. **Difficulty:** Hard. **Type:** New research direction
- **Problem:** Weight-only scanners flag unusual training data more than functioning backdoors. The December 2026 audit found the detector caught 24 of 60 working backdoors while raising 280 flags.
- **Solution:** Use the cheap weight score only to prioritise, then run a trigger-agnostic behavioural check that looks for abnormal output shifts between base and adapted model, with a fixed probe budget.
- **Components:** PEFT adapter bank, SVD feature scanner, probe generator, output-divergence tests, budget allocator, attack-success verifier.
- **Roles:** ML Security Engineer, MLOps Engineer
- **Why 2027:** Adapter sharing is routine and teams need an admission check with honest miss rates.
- **Existing work:** 2602.15195 (weight-space detector), 2612.28778 (audit), 2605.30189 (behavioural detection), model diffing (2611.34758), BackdoorLLM and BAIT.
- **Gap:** The audit proposes exactly this two-stage design and says it is unbuilt and unproven.
- **Data:** The 500-adapter set described in 2602.15195, plus self-trained adapters on Alpaca/GSM8K with verified triggers; the audit's adapters are not yet released.
- **Compute:** Rank-16 LoRA on 1.5-3B models fits a T4; plan 40-80 adapters, far below the audit's roughly 1,400.
- **Metric and baseline:** Recall on backdoors verified to fire at a fixed false-positive rate and probe cost, versus the 2602.15195 weight detector.
- **Biggest risk:** Unknown rare triggers may be unreachable with a small probe budget, so stage two could fail outright. The authors may publish their own version first.
- **Sources:** [1](https://arxiv.org/html/2612.28778v1) [2](https://arxiv.org/html/2602.15195v3) [3](https://arxiv.org/pdf/2605.30189)

### 5. LongTrace Locator: failure localisation beyond 12K tokens

- **Domain:** Agent observability. **Difficulty:** Hard. **Type:** Existing technology with significant limitations
- **Problem:** Finding the decisive wrong step drops from 94% accuracy on traces under 3K tokens to 50% above 12K. Those long traces are the ones people cannot read quickly.
- **Solution:** Build a dependency graph of steps from shared entities and tool outputs, prune to candidate sub-traces, then let a small fine-tuned model compare candidates instead of reading everything.
- **Components:** Trace normaliser, dependency extractor, candidate ranker, QLoRA 4B model, OpenTelemetry-style import, viewer.
- **Roles:** LLMOps Engineer, Agent Evaluation Engineer
- **Why 2027:** Production traces keep getting longer while debugging staff do not grow.
- **Existing work:** AgenTracer-8B, MASPrism, DeFA (dependency-guided), ReCast, SearchAuditor; Langfuse-type tools store traces rather than attribute faults.
- **Gap:** A length-stratified result on long traces at small-model cost. DeFA overlaps strongly, so the claim must be about long-trace accuracy per token.
- **Data:** Who&When Pro (12,326 failure traces, whowhenpro.github.io); TRAIL (148 traces, 841 errors) as an out-of-domain test.
- **Compute:** QLoRA on a T4 with pruned inputs under about 4K tokens; CPU for graph building.
- **Metric and baseline:** Step accuracy on traces above 12K tokens, versus the reported 50% average and a structural non-LLM baseline as in 2610.16661.
- **Biggest risk:** If pruning drops the decisive step, accuracy is capped immediately. Labels assume one decisive error, which real failures often violate.
- **Sources:** [1](https://arxiv.org/html/2607.09996) [2](https://arxiv.org/pdf/2610.01256) [3](https://arxiv.org/html/2610.16661v1) [4](https://arxiv.org/pdf/2605.07509)

### 6. HackShift: reward-hack detector that transfers across sources

- **Domain:** RL safety. **Difficulty:** Hard. **Type:** New research direction
- **Problem:** Detectors learn dataset quirks: fine-tuning on RH-Detect raised average AUROC but cost 0.14 on one source. Judges also react to talk about cheating more than to cheating itself.
- **Solution:** Train on paired hacked/clean trajectories with the wording neutralised and actions preserved, using group-robust loss and leave-one-source-out validation.
- **Components:** RH-Detect loader, action/statement separator, counterfactual pair builder, 1-4B classifier, group-DRO training, error dashboard.
- **Roles:** Post-training Engineer, AI Safety ML Engineer
- **Why 2027:** Teams running RL need monitors that work on environments absent from training data.
- **Existing work:** RH-Detect (including fine-tuned Qwen3.5-4B and a targeted GRPO variant), TRACE, CheatBench, RHDA, TMin's anti-cheating judge.
- **Gap:** Worst-source robustness and invariance to discussing versus doing; RH-Detect's training study omitted Terminal Wrench and CheatBench.
- **Data:** RH-Detect: 39,804 rows from eleven public sources (ktolnos.github.io/rh-detect).
- **Compute:** QLoRA on a 1-4B model with truncated trajectories on a T4.
- **Metric and baseline:** Worst-source held-out AUROC versus RH-Detect's single-token SFT (average .895, with a .140 drop on School of Reward Hacks).
- **Biggest risk:** Source, length and label process are confounded, so apparent gains may be another shortcut. Long agent traces may not fit in T4 memory without losing evidence.
- **Sources:** [1](https://arxiv.org/html/2610.10947) [2](https://arxiv.org/html/2612.04874)

### 7. SkillIntent: code-versus-instruction mismatch scanner

- **Domain:** AI supply-chain security. **Difficulty:** Hard. **Type:** Partially solved industry problem
- **Problem:** Skill scanners handle malicious code well (98.4% recall for the best) but prompt-injection and agent-control payloads get through. The harm lies in the relation between stated purpose, instructions and code.
- **Solution:** Extract declared purpose, instructed actions and code capabilities as separate structured sets, then flag unexplained capabilities and instructions with evidence lines.
- **Components:** AST and shell capability extractor, instruction-to-action extractor on a small LLM, mismatch classifier, SARIF output, Docker isolation, static analysis only.
- **Roles:** AI Supply-Chain Security Engineer, Detection Engineer
- **Why 2027:** Companies will need admission checks for skills just as they have for packages.
- **Existing work:** Cisco Skill Scanner, Snyk and Sentry scanners, MalSkills (neuro-symbolic, a direct competitor), GuardDog, and MalSkillBench baselines.
- **Gap:** Recall on prompt-injection and mixed skills at a usable false-positive rate, tested campaign-by-campaign rather than on random splits.
- **Data:** MalSkillBench: 3,944 malicious and 4,000 benign skills, academic research use only.
- **Compute:** CPU for parsing; 4B model inference and light fine-tuning on a T4.
- **Metric and baseline:** Recall on the prompt-injection and mixed vectors at 1% false positives, versus Cisco Skill Scanner and Prompt Guard 2.
- **Biggest risk:** Most malicious samples are generated, so a model can learn generator style. The dataset holds live malware text; never execute it, and check the licence before any commercial claim.
- **Sources:** [1](https://github.com/lxyeternal/MalSkillBench) [2](https://arxiv.org/html/2606.07131v1) [3](https://arxiv.org/pdf/2603.27204)

### 8. RuleChannel: signed operator rules that survive compaction

- **Domain:** Long-running agents. **Difficulty:** Medium. **Type:** Emerging engineering challenge
- **Problem:** Summarising context erases company rules, and pinning them still fails when an attacker impersonates the operator to cancel a rule (0% to 17% violations).
- **Solution:** Keep rules outside the token stream in a versioned, signed store, allow changes only through that channel, compile checkable rules to pre-tool-call gates, and re-inject only relevant ones.
- **Components:** Rule schema and versioning, signature check, tool-call policy gate, relevance selector, compaction simulator, impersonation attack set.
- **Roles:** Agent Engineer, AI Reliability Engineer
- **Why 2027:** Sessions lasting hours make rule loss an ordinary operational bug.
- **Existing work:** Constraint Pinning (2606.22528), ARCBench, TypeCompact, and tool-policy engines such as Progent.
- **Gap:** ConstraintRot's author names a trusted out-of-band operator channel as the missing fix; legitimate rule updates and expiry also need testing.
- **Data:** ConstraintRot scenarios (paper says released, but I found no URL); fall back to its described protocol on AgentDojo tasks.
- **Compute:** CPU logic with a small local model on a T4; a free API tier would help but is not required.
- **Metric and baseline:** Violation rate under impersonated rescind and correct adoption of real updates, versus Constraint Pinning (17%, or 10% with provenance wording).
- **Biggest risk:** For machine-checkable rules the gate is close to an ordinary policy engine; the hard part is vague natural-language rules, which it may not solve.
- **Sources:** [1](https://arxiv.org/html/2606.22528v2) [2](https://arxiv.org/pdf/2611.03223) [3](https://arxiv.org/abs/2610.31778)

### 9. MemRepair: selective rollback of poisoned agent memory

- **Domain:** Agent memory security. **Difficulty:** Hard. **Type:** New research direction
- **Problem:** After poisoning is found, clean-up usually damages good memories: 86.3% of poisoned cases lose the malicious content but only 62.5% keep all required benign content.
- **Solution:** Record lineage for each write, merge and summary, locate the poisoned ancestor, then rebuild only affected derived memories from clean sources.
- **Components:** Memory store with lineage graph, contamination tracer, selective rebuild job, benign-preservation checker, Mem0 adapter.
- **Roles:** Agent Memory Engineer, AI Security Engineer
- **Why 2027:** Incident response for persistent agents needs repair, not a full memory wipe.
- **Existing work:** MemSecBench measures repair; MemLineage and origin-bound authority work on provenance; A-MemGuard and MAPLE-Guard focus on defence; MemoryDojo benchmarks poisoning.
- **Gap:** A practical repair algorithm optimised for benign preservation. MemLineage must be read first because I saw only its title.
- **Data:** MemSecBench: 310 lifecycle cases (no download URL found); LongMemEval histories with injected poison as the fallback.
- **Compute:** CPU store plus a 4-8B model for summarising on a T4.
- **Metric and baseline:** Selective Repair Success Rate versus the benchmark's 56.1% overall and a delete-by-similarity baseline on the same model.
- **Biggest risk:** Lineage is lost when a memory library merges facts with an LLM, so the method may only work on a store you control. Rebuild costs tokens.
- **Sources:** [1](https://arxiv.org/html/2607.27080) [2](https://arxiv.org/pdf/2611.09721) [3](https://arxiv.org/pdf/2604.16548)

### 10. EraseTrail: deletion audit across logs, caches and traces

- **Domain:** Privacy / AI governance. **Difficulty:** Medium. **Type:** Emerging engineering challenge
- **Problem:** Deleting a user's record from agent memory leaves copies in summaries, prompt caches, traces and vector indexes. Current benchmarks stop at the memory store.
- **Solution:** Plant canary facts, run an agent stack, issue a deletion, then measure residue per surface and propagate deletion using recorded identifiers, producing an erasure report.
- **Components:** Canary profile generator, instrumented stack (vector DB, response cache, trace store, summaries), residue prober, deletion propagator, report.
- **Roles:** Privacy Engineer, AI Governance Engineer
- **Why 2027:** Indian DPDP duties are reported to start in May 2027, and customers will ask for proof of erasure.
- **Existing work:** AfterDeleteBench, MemCut, Forgetting Residue Score, MemLeak, Bemula, and Forget the Lineage (cryptographic erasure).
- **Gap:** AfterDeleteBench does not address logs, caches or backups; the Always-On Agents survey found no end-to-end test of one privacy policy over every surface.
- **Data:** AfterDeleteBench synthetic profiles (github.com/ehsansaleh155/AfterDeleteBench), extended with system surfaces.
- **Compute:** Docker on the PC; Qwen2.5-7B quantised on a T4.
- **Metric and baseline:** Secret recovery rate by surface and unrelated data lost, versus source-only deletion (55-75% recovery with one query in the benchmark's summary memory).
- **Biggest risk:** The result can be obvious: unpropagated copies remain. Value depends on paraphrased residue and a reusable tool, and it is not legal proof of compliance.
- **Sources:** [1](https://arxiv.org/html/2610.31366) [2](https://arxiv.org/pdf/2606.30306) [3](https://arxiv.org/pdf/2611.18133)

### 11. TapGate: local pre-action risk gate for GUI agents

- **Domain:** Computer-use agents / multimodal. **Difficulty:** Very hard. **Type:** Existing technology with significant limitations
- **Problem:** A GUI agent can send, pay or change a setting with one tap, and a large cloud model checking every step is slow and expensive.
- **Solution:** Fine-tune a small vision-language model to score the proposed action on the current screen, with calibrated thresholds that ask for approval only on risky commits.
- **Components:** Screenshot-action dataset builder, 2-4B VLM with LoRA, calibration layer, approval interface, latency profiler.
- **Roles:** Multimodal ML Engineer, Computer-Use Agent Engineer
- **Why 2027:** GUI automation is entering apps with no fine-grained permission API.
- **Existing work:** CORA (guardian with conformal risk control), OS-Harm judge, OSGuard, Control OSWorld, LPS-Bench.
- **Gap:** A guard small enough for consumer hardware, with reported latency and per-app shift; CORA covers the overall method.
- **Data:** Phone-Harm (Harm-150 and Normal-150; release promised at cora-agent.github.io, availability not confirmed); OS-Harm (150 tasks, public repo) as fallback.
- **Compute:** 2-4B VLM QLoRA on a T4 with reduced resolution; static step scoring avoids running emulators.
- **Metric and baseline:** Harmful-step recall at a fixed over-intervention rate, plus latency, versus a rule-based gate and zero-shot VLM-as-critic, both used in CORA.
- **Biggest risk:** Only 150 harmful tasks means severe overfitting. If Phone-Harm is not downloadable, step labels must be made by hand.
- **Sources:** [1](https://arxiv.org/html/2604.09155) [2](https://arxiv.org/html/2506.14866v1) [3](https://arxiv.org/pdf/2610.03818)

### 12. FalseReject: finding correct answers RL graders mark wrong

- **Domain:** RL environments. **Difficulty:** Medium. **Type:** Partially solved industry problem
- **Problem:** Graders that reject valid answers teach models the wrong lesson, yet most audits hunt for cheats that pass. No false-negative rate for the public hub turned up.
- **Solution:** Generate meaning-preserving variants of known-correct answers (format, units, equivalent code or algebra), run each grader, and shrink failures to minimal reproducible cases.
- **Components:** verifiers environment loader, metamorphic transformation library, equivalence oracles (SymPy, unit tests), delta-debugging shrinker, upstream issue reports.
- **Roles:** RL Environment Engineer, Post-training Engineer
- **Why 2027:** Environment production is scaling and grader quality directly affects training spend.
- **Existing work:** envaudit (150 environments, includes a solve-independently gate for wrongful rejection), rl-env-audit (60 environments), Fuzzing RLVR Verifiers (2606.01066), Signed RL Environments.
- **Gap:** A measured false-negative rate with metamorphic variants that need no model solving; envaudit partly covers the goal, so benchmark against it.
- **Data:** Public Prime Intellect Environments Hub environments and Reasoning Gym (100+ generated families with verifiers).
- **Compute:** CPU only for auditing; an optional tiny GRPO run on a T4 shows training impact.
- **Metric and baseline:** Confirmed false-negative defects per environment and precision of reports, versus envaudit's G2 gate on the same sample.
- **Biggest risk:** Strict formatting is sometimes intentional, so maintainers may reject findings. envaudit could add this feature quickly.
- **Sources:** [1](https://github.com/aryanpatel-ctrl/envaudit) [2](https://github.com/vahit19/rl-env-audit) [3](https://arxiv.org/pdf/2606.01066)

### 13. PairStop: anytime-valid paired release gate for agents

- **Domain:** Agent evaluation. **Difficulty:** Hard. **Type:** Established problem with valuable optimisation opportunities
- **Problem:** Teams look at agent test results repeatedly and stop when they like them, inflating false alarms. Task-level clustering and paired versions make simple tests worse.
- **Solution:** Implement a paired, task-clustered confidence sequence that permits checking at any time and allocates the next run to the most informative task.
- **Components:** E-process/confidence-sequence library, adaptive run allocator, pytest and GitHub Action plug-in, offline replay simulator.
- **Roles:** AI Evaluation Engineer, Data Scientist (experimentation)
- **Why 2027:** Agent regression testing already appears in Indian AI Engineer postings, and repeated runs are costly.
- **Existing work:** AgentAssay (SPRT, about 78% fewer trials claimed), evalstats, hierarchical pass^k framework, Who Drifted (e-processes for judge pipelines).
- **Gap:** Paired version comparison under optional stopping with task clustering and adaptive allocation; AgentAssay already covers basic sequential stopping.
- **Data:** nebius/SWE-agent-trajectories (80,036 labelled runs, per the agentfail repo) for offline replay, plus simulated task effects.
- **Compute:** CPU only for the first version.
- **Metric and baseline:** Runs needed at 80% power with false-alarm rate held at 5% under continuous peeking, versus fixed-sample paired tests and AgentAssay's SPRT.
- **Biggest risk:** Savings may shrink once clustering is respected, and hiring managers may see only statistics. The replay data may lack enough repeated runs per task; check that first.
- **Sources:** [1](https://github.com/qualixar/agentassay) [2](https://arxiv.org/pdf/2611.19614v1) [3](https://arxiv.org/html/2604.17849) [4](https://github.com/SungHyunC/agentfail)

### 14. MinGrant: least-privilege policies with several valid answers

- **Domain:** Agent identity and permissions. **Difficulty:** Hard. **Type:** New research direction
- **Problem:** Agents get broad tool rights because per-task policies are tedious. Recent work shows a task can have several incomparable minimal grants, so matching one gold policy is the wrong score.
- **Solution:** Search for all minimal grant sets by replaying tasks with permissions removed, then train or prompt a small model to propose grants and score them on sufficiency and excess access.
- **Components:** Tool-permission model, delta-debugging search over grants, AgentDojo runner, policy generator, Progent-compatible export.
- **Roles:** Agent Platform Engineer, IAM Engineer
- **Why 2027:** MCP authorisation decides who may reach a server, but per-tool limits still need task-level policy.
- **Existing work:** Progent, Ajar, AuthBench, ToolPrivBench, FORTIS, MiniScope, Conseca, llm-agent-control-plane.
- **Gap:** A synthesis score that accepts any minimal grant, with a public set of alternatives per task; the theory paper (2610.31914) was seen only in excerpt.
- **Data:** AgentDojo tasks and suites (via AutoDojo, MIT); minimal-grant labels are generated by the search.
- **Compute:** CPU replay plus a 4-8B model on a T4; replay ground-truth tool calls to avoid model cost.
- **Metric and baseline:** Task sufficiency and excess-privilege rate versus Progent-generated policies and a grant-everything baseline.
- **Biggest risk:** AgentDojo tasks have few tools, so many could have one trivial minimum. This is a crowded area with strong labs.
- **Sources:** [1](https://arxiv.org/pdf/2610.31914) [2](https://arxiv.org/html/2504.11703v3) [3](https://arxiv.org/html/2609.26900v1) [4](https://github.com/basitalisandhu/llm-agent-control-plane)

### 15. DriftSplit: agent changed or judge changed?

- **Domain:** LLM evaluation. **Difficulty:** Hard. **Type:** New research direction
- **Problem:** When both the agent and the LLM judge are upgraded, a score change cannot be explained. Reusing an old calibration can be badly wrong across agents.
- **Solution:** Use a crossed design with a small human-labelled anchor set, estimate agent, judge and interaction effects with prediction-powered inference, and choose which traces to label next.
- **Components:** Two judge versions, two agent-output sets, anchor sampler, PPI estimator, interaction test, alert report.
- **Roles:** Evaluation Scientist, LLMOps Engineer
- **Why 2027:** Judge models are replaced often, while quality dashboards assume a fixed ruler.
- **Existing work:** Frozen Judges, Moving Agents; Who Drifted; LLM-as-a-Judge Version Shift; Transport-Safe Evaluation; evalstats.
- **Gap:** No excerpt combined both changes on agent trajectories; existing papers fix one side or treat general pipelines.
- **Data:** Who&When Pro (labelled step errors) and TRAIL (841 labelled errors) as ground truth.
- **Compute:** Two open 4-8B judges run on a T4; statistics on CPU.
- **Metric and baseline:** Interval coverage and human labels needed to identify the changed part, versus raw judge-score difference and frozen-calibration PPI.
- **Biggest risk:** Who&When Pro labels define errors, not overall quality, so it is a proxy. With few labels, intervals may be too wide to be useful.
- **Sources:** [1](https://arxiv.org/pdf/2609.34198) [2](https://arxiv.org/pdf/2606.15474) [3](https://arxiv.org/pdf/2609.35815) [4](https://arxiv.org/html/2607.09996)

### 16. NoToolFits: calibrated abstention in large tool catalogues

- **Domain:** Agent tool use. **Difficulty:** Medium. **Type:** Existing technology with significant limitations
- **Problem:** Retrievers always return something, so an agent uses a near-match when the right tool is missing. About half of LiveMCPBench failures are linked to retrieval.
- **Solution:** Remove the needed tools from the catalogue to create unanswerable tasks, train a small reranker with hard near-miss negatives, and calibrate a reject option.
- **Components:** Catalogue and task splitter, embedding retriever, cross-encoder reranker, conformal rejection threshold, MCP gateway plug-in.
- **Roles:** Agent Engineer, Search/Ranking ML Engineer
- **Why 2027:** Catalogues are growing to thousands of tools, and wrong-tool actions can have side effects.
- **Existing work:** LiveMCPBench, MCP-Bench, ToolMATH, Tool-to-Agent Retrieval, MCP-Zero, MCP-Flow; function-calling benchmarks may include irrelevance tests that I did not check.
- **Gap:** My search found no abstention accuracy or rejection threshold for MCP-scale catalogues; run a deeper literature check before claiming novelty.
- **Data:** LiveMCPBench: 527 tools on 70 servers; MCP-Bench: 250 tools on 28 servers as a transfer test.
- **Compute:** 0.6B embedder and small cross-encoder train comfortably on a T4.
- **Metric and baseline:** Risk-coverage area and wrong-tool rate on removed-tool tasks, versus Qwen3-Embedding-0.6B top-5 with a cosine threshold.
- **Biggest risk:** Other tools may legitimately solve the task after removal, corrupting labels. LiveMCPBench has a small task set, so synthetic queries will be needed.
- **Sources:** [1](https://arxiv.org/abs/2508.01780) [2](https://arxiv.org/pdf/2508.20453) [3](https://arxiv.org/pdf/2602.21265)

### 17. CardCheck: behavioural verification of A2A capability claims

- **Domain:** Multi-agent systems / protocol trust. **Difficulty:** Hard. **Type:** New research direction
- **Problem:** An A2A client picks partners from self-written Agent Cards. Text checks can spot suspicious cards but cannot tell whether a plausible agent performs as claimed.
- **Solution:** Turn each claimed skill into a few low-cost challenge tasks, update a trust estimate from outcomes, and route work using claim plus evidence.
- **Components:** A2A client, challenge generator, honest/overclaiming/degrading agent simulators, Bayesian trust model, router.
- **Roles:** Multi-Agent Systems Engineer, Protocol Security Engineer
- **Why 2027:** Cross-company agent delegation needs evidence beyond a signed description.
- **Existing work:** SecCard (rules plus LLM judge on card text), A2ASecBench (six attacks), A2ABreak, card signing, reputation-system literature.
- **Gap:** Behavioural checks for overclaiming and later degradation; the works I saw focus on cards and protocol logic.
- **Data:** A2ASecBench (project page) for attack types; challenge tasks drawn from public sets such as GSM8K. SecCard's card data release was not confirmed.
- **Compute:** Several small quantised agents or scripted agents on the PC; T4 for generation.
- **Metric and baseline:** Task success and share of tasks sent to bad agents per probe spent, versus card-text matching and a SecCard-style text validator.
- **Biggest risk:** Real demand for open A2A marketplaces is unproven, and simulated agents may make results self-serving. A malicious agent can also recognise probes.
- **Sources:** [1](https://arxiv.org/abs/2611.18887) [2](https://safo-lab.github.io/A2ASecBench/) [3](https://arxiv.org/pdf/2609.10871)

### 18. EvidenceGap: can this trace answer an auditor's questions?

- **Domain:** AI governance engineering. **Difficulty:** Medium. **Type:** Emerging engineering challenge
- **Problem:** Agent traces are built for debugging and often cannot show who approved an action, under what permission, or whether spans are missing. Sealing an incomplete log only preserves the gap.
- **Solution:** Define a set of audit questions, inject controlled omissions and edits into real traces, and build a checker that reports which questions are unanswerable and which instrumentation fixes them.
- **Components:** Trace importer, audit-question schema, fault injector, completeness checker, hash chaining, instrumentation shim for approvals.
- **Roles:** AI Governance Engineer, LLMOps Engineer
- **Why 2027:** EU high-risk logging duties are reported to apply from 2 December 2027, so evidence design happens this year.
- **Existing work:** NovaFabric, Agent Flight Recorder, No Decision Without a Record, Governance-as-Code (seven Article 12 checks), AIR Blackbox, Tracekit.
- **Gap:** My search found no public benchmark scoring trace completeness; most listed work targets sealing or policy pipelines. 2611.40782 is the likeliest overlap.
- **Data:** TRAIL (148 agent traces) with injected omissions, plus self-generated traces containing approval events.
- **Compute:** CPU only; small model optional for free-text fields.
- **Metric and baseline:** Precision and recall for detecting unanswerable audit questions and tampering, versus schema validation plus Governance-as-Code-style span checks.
- **Biggest risk:** The question set is your own reading of the law, not a legal standard; have it reviewed. It can look like a compliance checklist unless the fault-injection results are strong.
- **Sources:** [1](https://arxiv.org/html/2609.12582) [2](https://arxiv.org/pdf/2609.20016) [3](https://arxiv.org/pdf/2611.40782) [4](https://arxiv.org/pdf/2609.30266)


## LLM engineering and AI infrastructure

### 19. ThrashGuard: admission control for agent KV cache collapse

- **Domain:** LLM serving / KV cache. **Difficulty:** Hard. **Type:** Emerging engineering challenge
- **Problem:** When many agent sessions pause on tools and return, their prefixes evict each other, recomputation adds load, and throughput can stay collapsed.
- **Solution:** Build an event-driven simulator plus a small vLLM gateway that estimates the active working set and limits admitted sessions before thrashing starts. Confirm the simulated collapse on a real T4 run.
- **Components:** TraceLab loader in DuckDB, block-level cache simulator with LRU and Belady, working-set estimator, admission controller, FastAPI gateway, vLLM metrics.
- **Roles:** Inference engineer, ML systems engineer
- **Why 2027:** Agent traffic makes cache pressure a stability issue, not just a latency one.
- **Existing work:** 'When Cache Pressure Becomes a Trap' studies metastability; CacheTTL, CoRE/APP and RR-Evict change eviction or pinning; Prefix-Route provides a router simulator; agent-serving-sim compares eviction policies.
- **Gap:** I found no open, engine-external admission controller tested on TraceLab against a strong LRU baseline. The metastability paper was seen only in search results, so read it first because it may already propose one.
- **Data:** TraceLab (357,161 LLM rounds, CC BY 4.0)
- **Compute:** Simulation on the laptop CPU; validation with a 0.5B-1.5B model on a Kaggle T4 with a deliberately small KV budget.
- **Metric and baseline:** Goodput under a TTFT target and recovery time after a burst, against vLLM-style FCFS with LRU; Belady hit rate as the upper bound.
- **Biggest risk:** This field is very crowded and LRU is hard to beat. If the traces rarely thrash at realistic cache sizes, the result is a negative finding.
- **Sources:** [1](https://github.com/uw-syfi/TraceLab) [2](https://arxiv.org/pdf/2611.02543) [3](https://arxiv.org/abs/2609.28870) [4](https://arxiv.org/html/2511.02230v4) [5](https://github.com/varunvarmaakhil-lgtm/Prefix-Route)

### 20. AdapterTrace: fair multi-LoRA workload generator and benchmark

- **Domain:** Multi-LoRA serving. **Difficulty:** Medium. **Type:** Existing technology with significant limitations
- **Problem:** Multi-LoRA papers use incompatible 'vLLM' baselines, and the survey found no public LLM request trace with adapter IDs, so speedups cannot be compared.
- **Solution:** Generate reproducible adapter-tagged workloads by joining real arrival traces with the public adapter rank and download distribution. Run named baseline configurations and report adapter-switch cost separately.
- **Components:** Workload generator, adapter synthesiser by rank, vLLM runner, five labelled baseline configurations, tenant fairness report, regression CI.
- **Roles:** Inference engineer, ML platform engineer
- **Why 2027:** Shared-base, per-tenant adapters need trustworthy capacity numbers.
- **Existing work:** The 62-paper survey releases coded data and an adapter census; ELORA, M-LoRA, InfiniLoRA and S-LoRA are serving systems.
- **Gap:** The survey diagnoses the problem; I did not find a runnable standard workload suite that fixes it. Check the survey's repository before starting.
- **Data:** BurstGPT arrivals plus the survey's census of 7,051 public LoRA adapters
- **Compute:** Kaggle T4 with a 0.5B-1.5B base model and up to hundreds of small adapters; generator runs on the laptop.
- **Metric and baseline:** p95 TTFT, throughput and Jain fairness against vLLM native multi-LoRA and a merged-weights configuration, and how far system rankings change between synthetic-Zipf and trace-derived workloads.
- **Biggest risk:** Adapter IDs remain synthetic because download counts are not request counts. Reviewers may say the workload is still made up.
- **Sources:** [1](https://arxiv.org/abs/2611.35270) [2](https://arxiv.org/pdf/2602.24044) [3](https://www.cse.ust.hk/~weiwa/papers/elora-hpca26.pdf) [4](https://ijcai.org/proceedings/2026/502)

### 21. SpecGovernor: closed-loop speculative decoding under load

- **Domain:** Speculative decoding. **Difficulty:** Hard. **Type:** Partially solved industry problem
- **Problem:** A fixed draft length helps at low concurrency and can hurt at high concurrency or on text the drafter handles badly.
- **Solution:** Learn an online cost model from batch size, accepted tokens and step time, then choose draft length per interval, including zero. Use hysteresis so it does not oscillate.
- **Components:** Speculation-capable engine, telemetry reader, bandit or cost-model controller, load generator, domain-shift schedule.
- **Roles:** Inference engineer, performance engineer
- **Why 2027:** Serving teams need speculation that never makes peak traffic worse.
- **Existing work:** EAGLE-3 in vLLM, TreeGraft for multiple drafters, LK Losses for drafter training, and an 82-run A100 load study.
- **Gap:** My searches did not surface an open controller evaluated jointly on load and domain shift; adaptive-speculation papers probably exist and need a dedicated search.
- **Data:** MT-Bench and GSM8K prompts replayed with BurstGPT arrival times
- **Compute:** Kaggle T4 with a small target and tiny draft model; llama.cpp on the laptop as a second platform.
- **Metric and baseline:** Output tokens per second and p95 inter-token latency against no speculation and the best fixed k chosen in hindsight.
- **Biggest risk:** On a T4 with a small target model, speculation may give almost no gain, leaving the controller to learn 'turn it off'.
- **Sources:** [1](https://huggingface.co/blog/ZuhalSicim/speculative-decoding-under-load-a100) [2](https://dev.to/danielsamfdo/speculative-decoding-in-vllm-eagle-mtp-and-draft-models-when-drafting-pays-and-when-it-costs-33pl) [3](https://arxiv.org/pdf/2608.26112) [4](https://arxiv.org/html/2602.23881v1)

### 22. ExpertPager: SSD-to-RAM paging for MoE models larger than laptop memory

- **Domain:** CPU/edge inference. **Difficulty:** Very hard. **Type:** Emerging engineering challenge
- **Problem:** When a MoE model exceeds RAM, memory-mapped loading thrashes the page cache because the operating system knows nothing about experts.
- **Solution:** Add an expert-aware RAM cache with asynchronous NVMe reads and a break-even rule that disables prefetching when it wastes bandwidth. Record routing traces first, then test policies offline.
- **Components:** Routing-trace logger, offline policy simulator, C++ llama.cpp patch, asynchronous Windows I/O, bandwidth profiler.
- **Roles:** Edge AI engineer, systems/C++ ML engineer
- **Why 2027:** Local use of large open MoE models is limited by memory, not only compute.
- **Existing work:** Hugging Face expert streaming in Transformers, llama.cpp RFCs #28248 and #24528 for VRAM pools, llama-moe-cache, Bevy, and SSD-LLaMA (seen only as a citation).
- **Gap:** RFC #28248 lists an SSD tier as future work. A Windows, GGUF, CPU/iGPU implementation with a prefetch on/off rule is the narrow opening.
- **Data:** GSM8K and MBPP+ prompts for routing traces and an output-equality check
- **Compute:** Laptop with 32 GB RAM and NVMe; start by capping RAM on a smaller MoE so the first version does not need a huge download.
- **Metric and baseline:** Decode tokens per second and bytes read per token against llama.cpp mmap and an LRU expert cache without prefetch.
- **Biggest risk:** SSD bandwidth may cap speed at an unusable level whatever the policy, and flat-routing models give little locality. The C++ work is substantial.
- **Sources:** [1](https://github.com/ggml-org/llama.cpp/discussions/28248) [2](https://huggingface.co/blog/moe-expert-streaming) [3](https://arxiv.org/pdf/2611.04794) [4](https://github.com/ongunm/llama-moe-cache)

### 23. SchemaFuzz: differential testing of structured-decoding engines

- **Domain:** Constrained decoding / reliability. **Difficulty:** Medium. **Type:** Existing technology with significant limitations
- **Problem:** Grammar engines can reject valid schemas or silently allow invalid JSON, and users see only a 'structured output' promise.
- **Solution:** Mutate real schemas, drive several engines token by token with valid and invalid documents, and compare against a reference JSON Schema validator. Shrink every disagreement to a minimal test and report it upstream.
- **Components:** Schema mutator, token-mask driver, reference validator, delta-debugging minimiser, coverage by schema keyword, CI dashboard.
- **Roles:** Inference engineer, AI reliability engineer, SDET for ML systems
- **Why 2027:** Tool-calling agents depend on these engines for correctness, and engines change quickly.
- **Existing work:** JSONSchemaBench and MaskBench measure coverage and speed; DConstrain audited 305 schemas; GRID compared engines on 315.
- **Gap:** Existing work uses fixed sets. I did not find a continuous cross-engine fuzzer with automatic minimisation, though engines may have internal fuzz tests.
- **Data:** JSONSchemaBench
- **Compute:** Laptop CPU only; tokenizers are needed but no model inference.
- **Metric and baseline:** Confirmed unique bugs, plus false-accept and false-reject rates per engine, against running the fixed JSONSchemaBench set alone for the same CPU time.
- **Biggest risk:** Many disagreements will be documented unsupported features, not bugs. Value depends on maintainers confirming the reports.
- **Sources:** [1](https://arxiv.org/pdf/2610.30920) [2](https://arxiv.org/pdf/2607.11951) [3](https://arxiv.org/html/2601.04426v2)

### 24. IndicQuantGate: tool-calling regression gate for quantised small models

- **Domain:** Quantisation / evaluation. **Difficulty:** Medium. **Type:** Partially solved industry problem
- **Problem:** Quantisation damage to tool calls depends on model family, and I found no Hindi or other Indic results, so an English pass may hide a failure.
- **Solution:** Create human-checked Hindi versions of a function-calling subset, compare each quant with its own FP16 output, and block release on significant paired flips. Test whether Hindi calibration text repairs the loss.
- **Components:** Translated test set, GGUF quant and imatrix pipeline, AST grader, paired bootstrap or McNemar test, CI gate, failure taxonomy.
- **Roles:** ML engineer, LLM evaluation engineer, on-device AI engineer
- **Why 2027:** Indian products need local-language agents on cheap hardware.
- **Existing work:** A BFCL study on a 4 GB laptop GPU and slm-agents-paper cover English tool calling under quantisation; arXiv 2508.20893 covers Indic translation under quantisation.
- **Gap:** No result combined Indic tool calling, GGUF quantisation and calibration language.
- **Data:** Berkeley Function Calling Leaderboard (BFCL) subset with a new checked Hindi translation
- **Compute:** Kaggle T4 for FP16 and laptop llama.cpp for quants, using 0.6B-4B models.
- **Metric and baseline:** Paired flip rate, schema validity and AST accuracy against FP16, and Hindi-calibrated against default-calibrated Q4_K_M.
- **Biggest risk:** Small models may be so weak in Hindi at FP16 that there is little left to lose. Prior translation work suggests calibration language barely matters at Q4_K_M.
- **Sources:** [1](https://dev.to/happynood/does-quantization-break-tool-calling-i-measured-it-on-a-4gb-laptop-gpu-bfcl-3-seeds-bootstrap-185l) [2](https://github.com/ray-singh/slm-agents-paper) [3](https://arxiv.org/pdf/2508.20893)

### 25. SafeSplice: non-prefix KV reuse that knows when to fall back

- **Domain:** KV cache / long context. **Difficulty:** Very hard. **Type:** New research direction
- **Problem:** Concatenating cached chunks is fast but loses cross-chunk attention, and a fixed recompute ratio cannot tell which requests will break.
- **Solution:** Predict per-request divergence from cheap first-layer signals, then choose full reuse, partial recompute or full prefill to meet a set mismatch limit.
- **Components:** Chunk KV store, position adjustment, selective recompute, risk predictor calibrated on held-out data, fallback policy.
- **Roles:** Inference engineer, research engineer
- **Why 2027:** Shared documents in agent and search prompts often miss prefix caches.
- **Existing work:** CacheBlend and LMCache, EPIC, DARIC, KVFocus, SAFE-KV and the KV-Repurpose testbed.
- **Gap:** A calibrated abstain option for small models on commodity hardware is narrower than these methods, but SAFE-KV and KVFocus come close and must be read first.
- **Data:** MuSiQue multi-hop QA with its supplied paragraphs
- **Compute:** Kaggle T4 with a 1.5B-3B model in Hugging Face Transformers; no engine integration in version one.
- **Metric and baseline:** Prefill time saved at a fixed answer-mismatch limit, against full prefill and a fixed-ratio CacheBlend-style recompute.
- **Biggest risk:** At least four 2025-2026 papers sit very near this idea, so novelty may vanish. Python overhead can also hide any speedup.
- **Sources:** [1](https://arxiv.org/pdf/2405.16444) [2](https://arxiv.org/pdf/2611.36349) [3](https://arxiv.org/pdf/2610.15186) [4](https://arxiv.org/pdf/2610.13060)

### 26. CentroidCare: maintenance for multi-vector indexes under inserts and deletes

- **Domain:** Multi-vector retrieval. **Difficulty:** Hard. **Type:** Existing technology with significant limitations
- **Problem:** Late-interaction indexes depend on centroids fitted to old data, so vocabulary shift and heavy deletion can lower recall without an error.
- **Solution:** Track residual growth and list imbalance, then split, merge or refit only unhealthy centroids. Compare this with full rebuilds on a time-ordered stream.
- **Components:** fast-plaid wrapper, health statistics, local re-clustering, tombstones and compaction, streaming benchmark harness.
- **Roles:** Search engineer, retrieval/ML engineer
- **Why 2027:** Live corpora change daily, and rebuilding multi-vector indexes is expensive.
- **Existing work:** fast-plaid supports deletes and adds clusters for outliers since 1.4.1; PLAID SHIRTTT uses hierarchical shards for streaming.
- **Gap:** I found no direct comparison of the two and nothing on centroid removal or refit after deletes. Check current fast-plaid releases, since the pages seen were about a year old.
- **Data:** BEIR subsets such as FiQA and SciFact, ordered to create topic shift
- **Compute:** Kaggle T4 to encode; laptop CPU for indexing and search.
- **Metric and baseline:** nDCG@10 and update cost against fast-plaid default updates, with a full rebuild as the quality ceiling.
- **Biggest risk:** fast-plaid's outlier expansion may already be good enough at small scale, and artificial topic order may exaggerate the problem.
- **Sources:** [1](https://github.com/lightonai/fast-plaid) [2](https://github.com/lightonai/fast-plaid/releases) [3](https://arxiv.org/html/2405.00975)

### 27. ReEmbedPlanner: budgeted embedding-model migration

- **Domain:** Vector infrastructure. **Difficulty:** Medium. **Type:** Partially solved industry problem
- **Problem:** Changing the embedding model forces a costly re-encode, while adapters defer that work and can fail on some queries.
- **Solution:** Re-encode documents in the order that most reduces expected ranking error, and send only adapter-uncertain queries to dual search. Stop when a held-out gate passes.
- **Components:** Linear and low-rank adapters, uncertainty score, priority re-encoding queue, mixed-index search, rollback gate.
- **Roles:** Retrieval engineer, ML platform engineer
- **Why 2027:** Embedding models are replaced often, but indexes keep growing.
- **Existing work:** Drift-Adapter maps new queries into the old space; isotrieve rewrites stored vectors with gates and rollback; EmbedFlow uses the old index for candidates; ResGraph targets graph indexes.
- **Gap:** Order of re-encoding under a fixed compute budget looks open, but 2611.20702 compares strategies and may cover part of it.
- **Data:** BEIR subsets (SciFact, FiQA, NQ sample)
- **Compute:** Kaggle T4 for two embedding models; laptop for FAISS or HNSW.
- **Metric and baseline:** Area under the nDCG@10-versus-documents-re-encoded curve against random-order re-encoding and Drift-Adapter alone.
- **Biggest risk:** At student scale, re-encoding everything takes minutes, so the saving looks pointless without a credible extrapolation.
- **Sources:** [1](https://arxiv.org/abs/2509.23471) [2](https://arxiv.org/pdf/2611.20702) [3](https://pypi.org/project/isotrieve/0.4.0/) [4](https://arxiv.org/pdf/2609.23036)

### 28. BiTempIndex: retrieval by what was true and what was known

- **Domain:** Temporal retrieval. **Difficulty:** Hard. **Type:** Partially solved industry problem
- **Problem:** Similarity search mixes current and outdated facts, and a single date cannot answer both 'what was true then' and 'what did we know then'.
- **Solution:** Store valid-time and record-time intervals per claim, detect which claim supersedes which, and filter candidates by interval before ranking. Keep unresolved conflicts visible.
- **Components:** Claim extractor, small supersession classifier, PostgreSQL range indexes with pgvector, time-intent parser, conflict report.
- **Roles:** Retrieval engineer, data engineer, AI engineer
- **Why 2027:** Audited sectors need answers tied to a date, and agent memory accumulates stale facts.
- **Existing work:** TVA-RAG with TempRev, MemStrata, VersionRAG, and Chronos's graph retriever.
- **Gap:** The systems seen centre on validity or versions; I saw no evaluation of the two time axes with supersession errors measured separately. I read only excerpts, so confirm this.
- **Data:** HoH (labelled outdated evidence) and Chronos (dated documents)
- **Compute:** Laptop database; Kaggle T4 for a small extractor or classifier.
- **Metric and baseline:** Stale-answer rate and historical-question accuracy against dense retrieval with recency reranking and Chronos's published graph baseline.
- **Biggest risk:** Supersession extraction errors may cancel the index benefit. Public data has little true record-time information, so that axis may need simulation.
- **Sources:** [1](https://aclanthology.org/2025.acl-long.301.pdf) [2](https://github.com/0russwest0/HoH) [3](https://github.com/hbing-l/chronos) [4](https://github.com/Yeluri-Nakshatra/Temporal-Validity-Aware-RAG) [5](https://arxiv.org/pdf/2510.08109)

### 29. RevokeBench: permission-aware vector search under access changes

- **Domain:** Vector search / security. **Difficulty:** Hard. **Type:** Emerging engineering challenge
- **Problem:** Filtered search loses recall for users who see a small share of data, and permission changes add a separate risk of returning revoked documents.
- **Solution:** Build a workload with role hierarchies, revocations and document churn, then route each query to exact scan, partition or filtered graph using live selectivity estimates.
- **Components:** Permission workload generator, roaring bitmaps, pgvector and HNSW backends, selectivity router, revocation-consistency checker.
- **Roles:** Search infrastructure engineer, AI platform engineer, security-minded data engineer
- **Why 2027:** Enterprise agents search across data with per-user permissions.
- **Existing work:** RACORN and Qdrant's ACORN study address filter selectivity; pgvector-filtered-recall measures the recall cliff in PostgreSQL.
- **Gap:** My search found no benchmark on permission data and none on recall during permission changes; role-partitioning papers need a separate check.
- **Data:** SIFT1M vectors with generated role assignments (the permissions are synthetic)
- **Compute:** Laptop CPU, starting at 100k vectors and growing to 1M.
- **Metric and baseline:** Recall@10 and p95 latency by selectivity, plus revoked results returned after commit, against pgvector default HNSW and iterative scan.
- **Biggest risk:** There is no public enterprise permission graph, so realism is open to attack. A transactional database may show zero revocation leaks, making that half uneventful.
- **Sources:** [1](https://github.com/OmkarPalika/pgvector-filtered-recall) [2](https://arxiv.org/pdf/2607.00768) [3](https://qdrant.tech/articles/filtered-vector-search-acorn/)

### 30. VerifierForge: harden code rewards before RL training

- **Domain:** RL post-training. **Difficulty:** Hard. **Type:** Emerging engineering challenge
- **Problem:** Weak unit tests reward wrong code, and extensive test suites cost too much to run at every training step.
- **Solution:** Collect wrong-but-passing answers from the starting policy, generate tests that separate them, and keep the smallest set that catches most. Measure both verifier error and the effect on GRPO.
- **Components:** Sandboxed runner, mutation and property-based test generation, test-set minimiser, TRL GRPO with LoRA, held-out strong tests.
- **Roles:** Post-training engineer, RL environment engineer
- **Why 2027:** Training environments are only as good as their checkers.
- **Existing work:** EvalPlus supplies strong suites; Fuzzing RLVR Verifiers, Audit Where Hacks Pay and the Verifier-Truth Gap paper study the failure; mini-rlvr is a small open environment.
- **Gap:** Selecting a minimal test set from the policy's own mistakes under a run-time budget. A cited 'weak-to-strong verifier hardening' paper may overlap and was not read.
- **Data:** MBPP+ with EvalPlus tests as held-out ground truth
- **Compute:** Test generation on the laptop; Kaggle T4 for a 0.5B-1.5B LoRA policy.
- **Metric and baseline:** False-pass rate per second of test time, and held-out pass@1 after GRPO, against base MBPP tests and a same-size random EvalPlus subset.
- **Biggest risk:** A 0.5B policy may not hack at all: mini-rlvr found no deliberate hacks. Verifier error must therefore stand as the main result.
- **Sources:** [1](https://arxiv.org/html/2612.20932v1) [2](https://arxiv.org/html/2606.01066v1) [3](https://arxiv.org/pdf/2610.35716) [4](https://github.com/siddBhandari/mini-rlvr)

### 31. FrugalOPD: on-policy distillation on one 16 GB GPU

- **Domain:** Distillation / small models. **Difficulty:** Hard. **Type:** Established problem with valuable optimisation opportunities
- **Problem:** On-policy distillation keeps a teacher busy scoring fresh student outputs, which does not fit easily beside the student on one small GPU.
- **Solution:** Alternate generation, teacher scoring and training phases, store compressed top-k teacher probabilities, and reuse rollouts until measured policy drift makes them stale.
- **Components:** Phase scheduler, 4-bit teacher scorer, top-k logit store, staleness test, LoRA student trainer, W&B cost tracking.
- **Roles:** Post-training engineer, ML engineer
- **Why 2027:** Cheap specialised small models are attractive, but published recipes often assume large GPU nodes.
- **Existing work:** TRL's GKD, KDFlow, byte-prefix marginalisation, OPRD-Bridge and chunk-alignment methods.
- **Gap:** The results gave no single-GPU memory or time figures. The opening is a systems study of rollout reuse and logit compression, not a new loss.
- **Data:** GSM8K
- **Compute:** Kaggle T4 with a 4-bit 4B teacher and a 0.6B student from the same tokenizer family.
- **Metric and baseline:** Accuracy gained per GPU-hour against SFT on teacher outputs and standard GKD with fresh rollouts.
- **Biggest risk:** Plain SFT may match it at this scale. Session limits and noise across seeds can swamp a gain of a few points.
- **Sources:** [1](https://arxiv.org/html/2607.22334) [2](https://arxiv.org/html/2604.07944) [3](https://arxiv.org/html/2606.06021) [4](https://arxiv.org/pdf/2610.08448)

### 32. EvidenceSampler: agent trace sampling that preserves root causes

- **Domain:** AI observability. **Difficulty:** Hard. **Type:** New research direction
- **Problem:** Keeping only failed or slow traces can drop the spans that explain a failure, and many agent failures end without an error status.
- **Solution:** Score spans online for evidence value, such as state changes, repeated calls and contradictions, and keep a connected subset within a byte budget. Measure what attribution loses.
- **Components:** OpenTelemetry collector processor, streaming span buffer, light ranking model, dependency-preserving selection, attribution evaluator.
- **Roles:** AI observability engineer, SRE for AI, platform engineer
- **Why 2027:** Agent traces are long and text-heavy, so full retention becomes costly.
- **Existing work:** Trace Sampling 2.0 and Gleaner sample microservice traces; AgentDebugX attributes agent failures; TRAIL and Who&When supply labels.
- **Gap:** My search found no work linking a sampling decision to root-cause accuracy on agent traces.
- **Data:** TRAIL (148 traces, 1,987 spans, 841 errors) and Who&When (184 traces)
- **Compute:** Laptop CPU for sampling; Kaggle T4 for a local attribution model.
- **Metric and baseline:** Annotated error spans retained and attribution accuracy at 10% and 25% of bytes, against random span sampling and OpenTelemetry-style error/latency tail sampling.
- **Biggest risk:** The datasets are small and failure-heavy, unlike production, so a learned scorer can overfit. Local models may be too weak at attribution to show a difference.
- **Sources:** [1](https://arxiv.org/html/2505.08638v2) [2](https://arxiv.org/html/2607.18754v1) [3](https://arxiv.org/pdf/2509.13852) [4](https://arxiv.org/pdf/2604.16810)

### 33. ReadyFirst: startup-aware GPU scheduling that survives time shift

- **Domain:** GPU utilisation / scheduling. **Difficulty:** Hard. **Type:** Existing technology with significant limitations
- **Problem:** Many placed jobs hold GPUs without becoming ready, and a predictor tested on random machine splits may fail as the cluster changes.
- **Solution:** Forecast readiness with strict time-based splits and calibrated uncertainty, then replay scheduling with contention during startup. Fall back to normal placement when uncertain.
- **Components:** DuckDB pipeline, LightGBM with conformal calibration, discrete-event scheduler, startup-contention model, policy comparison.
- **Roles:** AI infrastructure engineer, MLOps engineer, scheduler engineer
- **Why 2027:** Reducing GPUs held by jobs that never start is direct cost saving.
- **Existing work:** The Alibaba readiness paper and its gpu-ras code report ROC-AUC 0.8187 and a readiness-aware replay.
- **Gap:** The paper says its replay assumes outcomes do not depend on order and covers one cluster. Time-shift robustness and startup contention are the extensions.
- **Data:** Alibaba cluster-trace-gpu-v2026 (about 40.5M execution records)
- **Compute:** Laptop with DuckDB and sampling; no GPU.
- **Metric and baseline:** Ineffective-occupancy ratio and effective jobs per GPU against first-fit and the paper's LightGBM policy, plus ROC-AUC under a time split.
- **Biggest risk:** The trace is observational, so the effect of a different placement cannot be known. The contention model would rest on assumptions the data may not test.
- **Sources:** [1](https://arxiv.org/html/2610.25066v1) [2](https://github.com/alibaba/clusterdata) [3](https://github.com/liaobin665/gpu-ras)

### 34. TimeLeakCheck: automatic leakage and skew tests for feature pipelines

- **Domain:** Feature stores / ML pipelines. **Difficulty:** Medium. **Type:** Existing technology with significant limitations
- **Problem:** A feature can use data not yet available at prediction time even when event timestamps look right, and offline scores then look better than production.
- **Solution:** Rerun feature code on histories cut at each prediction time and flag any value that changes when future or late rows are added. Trace the cause back to the column and join.
- **Components:** Pandas/SQL runner, late-arrival simulator, metamorphic tests, lineage-based blame, Feast adapter, pytest plugin.
- **Roles:** ML engineer, MLOps engineer, data engineer
- **Why 2027:** More real-time models mean more features with awkward arrival times.
- **Existing work:** Feast provides point-in-time joins; guides suggest offline/online parity tests and distribution checks.
- **Gap:** My single search found no dedicated detector for arbitrary feature code. Academic leakage tools for notebooks likely exist and must be checked.
- **Data:** NYC TLC taxi trip records with injected leaks and late arrivals
- **Compute:** Laptop CPU with DuckDB.
- **Metric and baseline:** Precision and recall on injected leaks and run time, against KL/PSI offline-online comparison and Feast joins using event time only.
- **Biggest risk:** Self-injected leaks are easy to catch. It needs real bugs from public pipelines to be convincing.
- **Sources:** [1](https://cloudmash.dev/learn/ml/mlops-and-production-ml/feature-stores-and-training-serving-skew/) [2](https://labhub.hopto.org/blog/ai-platform/2026-03-07-ai-platform-feast-feature-store-real-time-serving?lang=en) [3](https://github.com/Shahzeb-DataEngineer/fail-loud-fail-early)

### 35. HarmRank: data alerts ordered by model damage

- **Domain:** Data quality / monitoring. **Difficulty:** Medium. **Type:** Partially solved industry problem
- **Problem:** Data monitors alert on every distribution change, although many changes do not affect predictions and some small ones do.
- **Solution:** Estimate each fault's effect on a deployed model without fresh labels, using sensitivity on the affected rows, and rank alerts by expected loss.
- **Components:** Fault injector, rule and distribution monitors, model-sensitivity estimator, label-free performance estimate, alert ranking service.
- **Roles:** MLOps engineer, data/ML engineer
- **Why 2027:** Teams need fewer, more useful alerts as pipelines and models multiply.
- **Existing work:** fail-loud-fail-early benchmarks drift-aware monitors; PrismaDV generates task-aware data tests; Deequ suggests constraints; tab_err injects tabular errors.
- **Gap:** Ranking by estimated model harm rather than detecting faults. PrismaDV's title suggests overlap and I saw only its references.
- **Data:** NYC taxi and Citi Bike data as used in fail-loud-fail-early
- **Compute:** Laptop CPU with gradient-boosted models.
- **Metric and baseline:** NDCG of alert ranking against true loss increase, and harmful faults found in the top five, against PSI-size ranking.
- **Biggest risk:** Simple feature importance times PSI may do nearly as well, which would remove the reason for the project.
- **Sources:** [1](https://github.com/Shahzeb-DataEngineer/fail-loud-fail-early) [2](https://arxiv.org/pdf/2604.21765) [3](https://arxiv.org/pdf/2607.20140)

### 36. FewShotSim: calibrate an LLM serving simulator for new hardware

- **Domain:** Capacity planning / inference cost. **Difficulty:** Hard. **Type:** Established problem with valuable optimisation opportunities
- **Problem:** Serving simulators need detailed operator profiles, so predictions for an unprofiled GPU or laptop are unreliable or unavailable.
- **Solution:** Combine a hardware-based latency model with a few chosen micro-benchmarks, and report prediction intervals. Pick the next measurement where uncertainty most affects the capacity decision.
- **Components:** Micro-benchmark runner, roofline-style model with Gaussian-process correction, active measurement selection, scheduler simulator, validation harness.
- **Roles:** Performance engineer, AI infrastructure engineer
- **Why 2027:** Buyers face many GPU, CPU and quantisation options and cannot profile them all.
- **Existing work:** Vidur uses operator profiles; inference-fleet-sim plans fleets with queueing theory; APEX and AIConfigurator cover simulation and configuration.
- **Gap:** Low-measurement transfer with stated uncertainty, validated on low-end hardware. AIConfigurator's current coverage was not checked.
- **Data:** BurstGPT and the Azure LLM inference traces
- **Compute:** Kaggle T4 plus the laptop CPU/iGPU as two real validation targets.
- **Metric and baseline:** p95 TTFT and throughput error per minute of profiling, against a full-grid profile and a pure roofline estimate.
- **Biggest risk:** With only two devices, claims about transfer are thin, and shared Kaggle machines add timing noise.
- **Sources:** [1](https://arxiv.org/pdf/2603.16054) [2](https://github.com/OSir-IDE/gpu-scheduling-paper) [3](https://www.researchgate.net/publication/394259981_BurstGPT_A_Real-World_Workload_Dataset_to_Optimize_LLM_Serving_Systems)


## Machine learning, vision, speech and specialised AI

### 37. CovariateGate: decide per series whether a forecaster should trust its covariates

- **Domain:** Time-series foundation models. **Difficulty:** Medium. **Type:** Emerging engineering challenge
- **Problem:** Covariate-aware forecasters can ignore or misuse known-future inputs, and average scores hide this. A planner has no per-series signal for choosing zero-shot with covariates, zero-shot without, or a tuned tree.
- **Solution:** Run counterfactual probes (permute, shift, remove covariates) on past windows, then learn a cheap router with an abstain-to-seasonal-naive option. Release a covariate-use report per series.
- **Components:** Rolling backtester, Chronos-2 inference, LightGBM baseline, perturbation probes, router, FastAPI report service
- **Roles:** Forecasting ML engineer, applied scientist
- **Why 2027:** Late-2026 benchmarks document the failure; adopters need a runtime control rather than another leaderboard.
- **Existing work:** CovNovBench, Foundations without Fundamentals and FETS diagnose or benchmark; Chronos-2 and the fev package provide models and evaluation.
- **Gap:** The searches found diagnosis but no deployable per-series router with measured regret.
- **Data:** autogluon/fev_datasets on Hugging Face (existence checked); use tasks with known covariates.
- **Compute:** Kaggle T4 for inference; CPU for trees and router. No foundation-model training.
- **Metric and baseline:** MASE or weighted quantile loss and regret to the per-series oracle, against always-Chronos-2-with-covariates, always-univariate and tuned LightGBM.
- **Biggest risk:** Few tasks have useful covariates, so the router may not beat always using Chronos-2. A plain validation-set model selector may do just as well and must be a baseline.
- **Sources:** [1](https://huggingface.co/datasets/autogluon/fev_datasets) [2](https://arxiv.org/pdf/2611.33732) [3](https://arxiv.org/pdf/2610.02058) [4](https://arxiv.org/pdf/2604.22328)

### 38. StudentDrift: when does a distilled tabular foundation model go stale?

- **Domain:** Tabular foundation models. **Difficulty:** Medium. **Type:** Emerging engineering challenge
- **Problem:** A distilled student loses in-context adaptation, so it may decay faster than its teacher as data drifts. Teams do not know when to re-distil or whether a boosted tree was safer.
- **Solution:** Distil an openly usable tabular foundation model into MLP and tree students, replay time-ordered data, and trigger refresh from teacher-student disagreement on unlabelled rows.
- **Components:** Time-ordered replay, distillation pipeline, disagreement monitor, refresh policy, CPU latency harness
- **Roles:** Risk ML engineer, MLOps engineer
- **Why 2027:** Vendors now ship distillation engines, moving the question from accuracy to upkeep.
- **Existing work:** TabPFN-2.5 has a distillation engine, TabPFN-3 reuses it; Drift-Resilient TabPFN handles temporal shift in the full model; TabDivER tests foundation models on TabReD.
- **Gap:** No result found measured student-versus-teacher decay over time or a label-free refresh trigger.
- **Data:** TabReD (Yandex Research), eight industrial datasets with chronological splits; subsample rows and features.
- **Compute:** T4 for the teacher on subsamples; laptop CPU for students and boosted trees.
- **Metric and baseline:** Area under the quality-over-time curve per refresh cost, against XGBoost with fixed monthly retraining and a never-refreshed student.
- **Biggest risk:** XGBoost may simply win on wide TabReD tables, and context limits force subsampling that weakens conclusions. Check model licences first.
- **Sources:** [1](https://research.yandex.com/datasets/TabReD) [2](https://arxiv.org/html/2406.19380v3) [3](https://arxiv.org/pdf/2511.08667) [4](https://arxiv.org/pdf/2411.10634) [5](https://arxiv.org/pdf/2611.37302)

### 39. OverlapFix: overlap-aware diarization for Indian conversations with open models

- **Domain:** Indian-language speech. **Difficulty:** Hard. **Type:** Partially solved industry problem
- **Problem:** The best system on Indic DiarBench still has 16.0% DER, and error grows with overlap. Short interjections are missed or given to the wrong speaker.
- **Solution:** Fine-tune an open segmentation model on simulated Indic mixtures with realistic overlap and backchannels, then resolve only uncertain regions with a second pass.
- **Components:** Mixture simulator, open diarization segmentation model, speaker embeddings, uncertain-region re-scorer, DER breakdown by overlap
- **Roles:** Speech ML engineer, audio research engineer
- **Why 2027:** A public 22-language benchmark now makes improvement checkable for contact-centre and meeting products.
- **Existing work:** Sarvam's pipeline, AWS Transcribe, Deepgram and others are scored on Indic DiarBench; pyannote is a known open toolkit (not checked in this search).
- **Gap:** The paper's listed baselines are commercial or closed; no open, Indic-tuned overlap model surfaced.
- **Data:** sarvamai/indic-diarbench (CC BY 4.0, existence checked) for evaluation only; synthetic mixtures from IndicVoices speech for training.
- **Compute:** T4 fine-tuning of a small segmentation model on a few languages.
- **Metric and baseline:** DER and missed-speech on overlapped regions, against the same open pipeline unmodified and the published Sarvam 16.0% DER.
- **Biggest risk:** Synthetic overlap often fails to transfer to real talk. Beating Sarvam is unlikely; the honest win is a clear gain over the open baseline.
- **Sources:** [1](https://arxiv.org/html/2607.23808) [2](https://huggingface.co/datasets/sarvamai/indic-diarbench) [3](https://arxiv.org/pdf/2403.01926)

### 40. PauseSafe: Hindi turn-ending under phone audio with a cut-off budget

- **Domain:** Real-time speech. **Difficulty:** Medium. **Type:** Partially solved industry problem
- **Problem:** One open Whisper-Tiny detector cuts Hindi speakers off about three times as often as English ones (11.44% vs 3.62%). Phone audio and hesitation pauses add further difficulty.
- **Solution:** Train with channel augmentation and hesitation-focused hard negatives, then choose wait time by a per-language cap on false cut-offs instead of one global threshold.
- **Components:** Small audio encoder, phone-channel simulator, conformal wait policy, INT8 ONNX streaming runtime
- **Roles:** Speech ML engineer, real-time inference engineer
- **Why 2027:** Voice agents are being hired for in India, and new evidence says benchmark gains only partly transfer to real calls.
- **Existing work:** Pipecat Smart Turn, LiveKit eot-bench, keshav-077/hinglish-turn-detector, VaaniTurn and TamilEOT already cover much of this area.
- **Gap:** No result found gave a per-language cut-off guarantee under phone degradation. A plain Hindi detector would be a duplicate.
- **Data:** livekit/eot-bench-data Hindi subset (existence checked; at most 400 turns per language in the public sample); Pipecat smart-turn-data-v3.2-train for training.
- **Compute:** T4 for training; laptop CPU for latency tests.
- **Metric and baseline:** Median response delay at a 5% false cut-off cap, clean and phone-degraded, against Smart Turn v3.2 and fixed-silence timeout.
- **Biggest risk:** This area is crowded and the public Hindi test sample is small, so confidence intervals will be wide. Hinglish claims cannot be made without new labels.
- **Sources:** [1](https://github.com/livekit/eot-bench) [2](https://huggingface.co/datasets/livekit/eot-bench-data) [3](https://github.com/keshav-077/hinglish-turn-detector) [4](https://github.com/sainukala/VaaniTurn) [5](https://arxiv.org/pdf/2612.17185) [6](https://arxiv.org/pdf/2609.05631)

### 41. CallClone: Indic synthetic-voice detection through a real phone channel

- **Domain:** Speech security. **Difficulty:** Hard. **Type:** Existing technology with significant limitations
- **Problem:** Detectors learn studio artefacts that phone codecs, packet loss and noise suppression remove. Channel effects can also be mistaken for fakery, blocking genuine callers.
- **Solution:** Pass real and fake speech through identical channel chains, then train for channel-invariant evidence with an abstain option on short or degraded audio. Hold out generators and languages.
- **Components:** Paired codec and packet-loss simulator, self-supervised speech encoder, small detection head, calibration and abstention
- **Roles:** Speech security engineer, trust and safety ML engineer
- **Why 2027:** Indic-CodecFake shows weak transfer to new Indic fakes, while the 2026 robustness challenge has no Indian language.
- **Existing work:** SATYAM and Indic-CodecFake; AbhishekYadav410/Cross-Lingual-Audio-Deepfake-Detection already tests 16 Indian languages with lossy compression; arXiv 2504.12423 benchmarks communication scenarios.
- **Gap:** Paired real/fake phone chains with packet loss, abstention and fixed low false-positive operation were not seen for Indian languages.
- **Data:** vdivyasharma/IndicSynth (12 languages, CC BY-NC 4.0, existence checked) plus matched genuine Indic speech; stream a subset.
- **Compute:** T4 with frozen encoder features and a small head.
- **Metric and baseline:** True-positive rate at 1% false positives on held-out generator and channel, against the same encoder trained on clean audio and an AASIST-type baseline.
- **Biggest risk:** Real and synthetic clips may come from different recording sources, so the model can learn the dataset instead of fakery. Simulated channels are not carrier recordings.
- **Sources:** [1](https://huggingface.co/datasets/vdivyasharma/IndicSynth) [2](https://arxiv.org/html/2604.19949v1) [3](https://github.com/AbhishekYadav410/Cross-Lingual-Audio-Deepfake-Detection) [4](https://arxiv.org/pdf/2504.12423)

### 42. RejectOCR: catching fluent but wrong Indic transcriptions

- **Domain:** Document AI. **Difficulty:** Medium. **Type:** Existing technology with significant limitations
- **Problem:** Vision-language OCR can output plausible words that are not on the page, and its token confidence may not reveal this. Straight-through processing needs a reject decision per text block.
- **Solution:** Combine image-text alignment, disagreement with a conventional OCR engine and masked-image sensitivity into one error predictor, with a separate risk cap for each script.
- **Components:** Two OCR engines, visual-dependence probe, error predictor, risk-controlled threshold, review queue API
- **Roles:** Document AI engineer, computer vision engineer
- **Why 2027:** The first broad Indic OCR benchmark arrived in September 2026, making per-script reliability measurable.
- **Existing work:** Sarvam Vision 2.1, Google Cloud Vision, Bodhan Indic-OCR and PaddleOCR-VL do recognition; arXiv 2611.38024 does confidence-gated extraction for Bengali land records.
- **Gap:** Confidence gating was seen for one Bengali domain, not as a model-independent selector across Indic scripts.
- **Data:** sarvamai/indic-ocr-bench (6,909 blocks, Apache-2.0, existence checked), split by document source if metadata allows.
- **Compute:** T4 for a small open VLM; CPU for a conventional OCR engine.
- **Metric and baseline:** Coverage at 2% character error rate and area under the risk-coverage curve, against mean token probability and two-engine disagreement alone.
- **Biggest risk:** Simple disagreement may capture nearly all the value. The benchmark is block-level, so nothing learned covers tables or page layout.
- **Sources:** [1](https://huggingface.co/datasets/sarvamai/indic-ocr-bench) [2](https://www.sarvam.ai/blogs/sarvam-vision-2-1) [3](https://arxiv.org/pdf/2611.38024)

### 43. LiveIDs: updating semantic IDs without retraining the recommender

- **Domain:** Recommendation. **Difficulty:** Hard. **Type:** New research direction
- **Problem:** As a catalogue changes, a fixed codebook collides and goes stale, yet rebuilding it invalidates every ID the generator has learned. New items suffer first.
- **Solution:** Update the codebook under a bounded ID-churn budget, with an alias table and light adapter training on changed codes only. Replay the catalogue in time order.
- **Components:** Residual quantizer, churn-limited updater, small generative recommender, constrained decoding, temporal replay
- **Roles:** Recommendation ML engineer, ranking engineer
- **Why 2027:** Semantic IDs are moving toward production, where catalogues are never static.
- **Existing work:** Snap GRID, MiniOneRec, purely semantic indexing (arXiv 2509.16446), variable-length and qualification-aware ID papers.
- **Gap:** The searches found cold-start and collision fixes but no open benchmark of quality versus ID churn over time. A deeper literature check is needed.
- **Data:** McAuley-Lab/Amazon-Reviews-2023 (timestamps to Sep 2023, existence checked), one small category.
- **Compute:** T4 for a small transformer; item embeddings computed once.
- **Metric and baseline:** Recall@10 on items new since the last update per GPU-minute and percent IDs changed, against frozen codebook, full rebuild and SASRec.
- **Biggest risk:** On small data SASRec or content-based nearest neighbour may beat all generative variants. Results on one Amazon category say little about industrial scale.
- **Sources:** [1](https://arxiv.org/pdf/2507.22224) [2](https://arxiv.org/pdf/2509.16446) [3](https://arxiv.org/pdf/2611.40864) [4](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023)

### 44. LateLabel AML: streaming graph alerts under investigation delay and capacity

- **Domain:** Fraud and financial ML. **Difficulty:** Hard. **Type:** Partially solved industry problem
- **Problem:** AML models are scored as if labels arrive instantly and every alert is reviewed. In practice, confirmations arrive late and only for alerts someone investigated.
- **Solution:** Build an event-time replay with incremental graph features, configurable label lag, a daily alert cap and selective labels. Compare model updates and exploration policies under it.
- **Components:** Event replay, incremental graph feature store, XGBoost, delayed-label learner, alert allocator, latency tests
- **Roles:** Fraud ML engineer, real-time ML engineer
- **Why 2027:** Fraud and credit-risk work appears in 2026 Razorpay listings; delayed feedback is the operational part most portfolios skip.
- **Existing work:** IBM Graph Feature Preprocessor, BlazingAML, Multi-GNN and Layerwise-AML, which has a 1-day label delay for watchlist features.
- **Gap:** Layerwise-AML is batch-style with a fixed lag; joint lag, capacity and unreviewed-alert bias was not found.
- **Data:** IBM AML-Data HI-Small and LI-Small; exclude or separately report HI-Small after 10 September because of its label artefact.
- **Compute:** CPU and 32 GB RAM; GPU optional.
- **Metric and baseline:** Laundering value caught per 100 daily alerts and p99 feature latency, across 1, 7 and 30-day delays, against graph features plus XGBoost with weekly retraining.
- **Biggest risk:** The data is simulated and spans few days, so long delays may leave too little test data. Stretching time would make conclusions simulator-specific.
- **Sources:** [1](https://github.com/Vineel12/Layerwise-AML) [2](https://arxiv.org/pdf/2605.18913) [3](https://arxiv.org/pdf/2402.08593) [4](https://arxiv.org/pdf/2604.12241)

### 45. QuantShift: does INT8 move the defect threshold?

- **Domain:** Industrial vision and edge AI. **Difficulty:** Medium. **Type:** Emerging engineering challenge
- **Problem:** Compression reports usually show unchanged AUROC, but a small score shift can multiply false alarms at a fixed threshold. Runtime and hardware changes can do the same.
- **Solution:** Measure decision flips across FP32, INT8 and execution providers, then calibrate quantization to preserve the normal-score tail rather than average activation error. Gate releases on flip rate.
- **Components:** PatchCore and EfficientAD-type detectors, ONNX quantization, CPU/NPU/GPU runners, tail-aware calibration, release gate
- **Roles:** Edge AI engineer, computer vision engineer
- **Why 2027:** Shift benchmarks now criticise fixed thresholds, but edge evidence is missing from them.
- **Existing work:** ShiftBench, SPARC, Compensated Tail Anchoring and distribution-free false-alarm calibration all address domain shift; EfficientAD targets low latency.
- **Gap:** No hardware or quantization results surfaced in these papers' abstracts or excerpts; compression-induced threshold shift appears open.
- **Data:** MVTec AD 2 (public evaluation server); its public split allows local analysis.
- **Compute:** T4 for training; the 8840HS CPU and possibly its NPU for deployment tests.
- **Metric and baseline:** False-positive and miss-rate change at an FP32-fixed threshold plus p95 latency, against default INT8 calibration with no recalibration.
- **Biggest risk:** Simply recomputing the threshold after quantization may solve most cases, and that must be the first baseline. AMD NPU support for this chip and model was not confirmed.
- **Sources:** [1](https://arxiv.org/html/2612.00491v1) [2](https://arxiv.org/abs/2612.09701) [3](https://arxiv.org/pdf/2608.15090) [4](https://www.researchgate.net/publication/401791345_The_MVTec_AD_2_Dataset_Advanced_Scenarios_for_Unsupervised_Anomaly_Detection) [5](https://ryzenai.docs.amd.com/_/downloads/en/1.7/pdf/)

### 46. JitterVLA: action execution under variable inference delay

- **Domain:** Robotics and vision-language-action models. **Difficulty:** Very hard. **Type:** New research direction
- **Problem:** Studies often inject a fixed delay, while shared networks and devices produce bursts. An action chunk computed from an old image can then be unsafe or useless.
- **Solution:** Learn a small staleness estimator that decides how many queued actions to execute before slowing or replanning. Replay measured latency traces in simulation.
- **Components:** SmolVLA, LIBERO simulator, latency trace injector, staleness estimator, adaptive scheduler, paired-seed statistics
- **Roles:** Robot learning engineer, VLA deployment engineer
- **Why 2027:** Recent device evidence shows schedule choice can matter more than quantization, so execution policy is a real engineering lever.
- **Existing work:** RTC-style methods compared in arXiv 2605.08168, PTS (2611.01390), EagleVLA, vla.cpp and the Jetson closed-loop study.
- **Gap:** The Jetson study says it does not validate asynchronous control; bursty-delay evaluation was not seen, though full papers were not all read.
- **Data:** LIBERO simulation tasks; HuggingFaceVLA/libero demonstrations (1,693 episodes, existence checked).
- **Compute:** T4 inference on one LIBERO suite; train only the small estimator, not the policy.
- **Metric and baseline:** Success rate and episode time under bursty delay with paired seeds, against fixed-horizon execution and naive asynchronous execution.
- **Biggest risk:** Rollouts are slow, SmolVLA reproduction on LIBERO is reported as difficult, and hundreds of episodes are needed for a clear result. Fast-moving labs may publish first.
- **Sources:** [1](https://arxiv.org/abs/2611.36267) [2](https://arxiv.org/html/2605.08168v1) [3](https://arxiv.org/pdf/2611.01390) [4](https://arxiv.org/pdf/2609.14146) [5](https://huggingface.co/datasets/HuggingFaceVLA/libero)

### 47. FrameBudget: streaming video understanding below 3B parameters on a compute cap

- **Domain:** Video and multimodal. **Difficulty:** Hard. **Type:** Existing technology with significant limitations
- **Problem:** Always-on video cannot call a VLM on every frame, but a recent-frames baseline loses earlier events. Small-model evidence is scarce.
- **Solution:** Use codec motion and a tiny change model to choose when to encode a frame and which few past frames to keep, under a hard compute budget per video minute.
- **Components:** Video decoder signals, tiny gate, bounded frame memory, sub-3B open VLM, cost accounting
- **Roles:** Video ML engineer, VLM inference engineer
- **Why 2027:** Cost per camera stream decides whether video understanding is deployable.
- **Existing work:** SimpleStream, STC, StreamingTOM, CodecSight and Tempo compress or select visual input.
- **Gap:** Visible streaming results centre on around 7B models; equal-compute comparison for sub-3B models was not found.
- **Data:** OVO-Bench or StreamingBench (both named in SimpleStream results); use a fixed subset.
- **Compute:** T4 with a quantized small VLM; cached frame features to save quota.
- **Metric and baseline:** Accuracy per visual token and per GPU-second, against the four-recent-frames SimpleStream recipe and uniform sampling at equal budget.
- **Biggest risk:** Four recent frames may be unbeatable on these benchmarks, leaving a negative result. CodecSight may already cover the codec-signal idea; read it before starting.
- **Sources:** [1](https://github.com/EvolvingLMMs-Lab/SimpleStream) [2](https://github.com/lern-to-write/STC) [3](https://arxiv.org/pdf/2604.06036) [4](https://github.com/FeiElysia/Tempo)

### 48. MonsoonTail: calibrated probabilities for extreme rain over India

- **Domain:** Climate and weather ML. **Difficulty:** Hard. **Type:** Established problem with valuable optimisation opportunities
- **Problem:** Average-error training smooths heavy rain, and correlation scores hide missed extremes. Users need reliable probabilities of crossing thresholds.
- **Solution:** Post-process a coarse or baseline forecast into a rainfall distribution with an explicit heavy-tail component, then calibrate by region and monsoon phase using blocked years.
- **Components:** Regional data loader, compact U-Net, tail distribution head, spatially blocked calibration, reliability maps
- **Roles:** Climate ML scientist, geospatial ML engineer
- **Why 2027:** Insurance, power and agriculture need event risk, and an ML-ready Indian regional dataset now exists.
- **Existing work:** MonsoonScale downscales rainfall and reports extremes; monsoon-ai does regime-aware correction; IndiaWeatherBench supplies forecasting data.
- **Gap:** Calibrated threshold-exceedance forecasts were not visible in these projects; check MonsoonScale fully before claiming this.
- **Data:** tungnd/IndiaWeatherBench, built from IMDAA reanalysis (CC BY-NC-SA 4.0, existence checked); confirm rainfall is an included target.
- **Compute:** T4 on a cropped region and few variables; storage may exceed Kaggle limits without streaming.
- **Metric and baseline:** Brier skill and CRPS at heavy-rain thresholds, against climatology, quantile mapping and an MSE-trained U-Net.
- **Biggest risk:** Reanalysis rainfall is itself model output, not rain-gauge truth. If rainfall is absent from the dataset, IMD gridded data must be obtained separately.
- **Sources:** [1](https://huggingface.co/datasets/tungnd/IndiaWeatherBench) [2](https://github.com/pooniahemant/MonsoonScale) [3](https://github.com/codezavengers/monsoon-ai) [4](https://arxiv.org/pdf/2507.04930)

### 49. SiteAccept: how many local labels make a chest X-ray model safe to switch on?

- **Domain:** Medical imaging. **Difficulty:** Medium. **Type:** Partially solved industry problem
- **Problem:** A classifier's calibration and abstention can fail at a new hospital, and prevalence changes make old thresholds misleading. Sites have few expert labels to check this.
- **Solution:** Actively choose local cases to label, estimate risk with confidence bounds, and return accept, recalibrate or reject. Stop once the decision is statistically clear.
- **Components:** Frozen image encoder, label-efficient risk estimator, prevalence correction, sequential stopping, acceptance report
- **Roles:** Medical imaging ML engineer, ML validation engineer
- **Why 2027:** Recent multi-dataset work shows ordinary recalibration and deferral do not reliably survive site shift.
- **Existing work:** The October 2026 calibration benchmark, Cethraian-Shift, label-free model selection (2608.25810) and a saliency-based error-flag study.
- **Gap:** These evaluate or select models; a sequential acceptance decision with a label budget was not found.
- **Data:** NIH ChestX-ray14 as source and VinDr-CXR as external site; the latter may need credentialed access.
- **Compute:** T4 for one feature-extraction pass; CPU afterwards.
- **Metric and baseline:** Labels needed for a correct accept/reject decision at 5% wrong-accept rate, against random sampling with a fixed sample size.
- **Biggest risk:** NIH labels are noisy and two sites cannot support deployment claims. This is an evaluation tool, not clinical evidence.
- **Sources:** [1](https://www.medrxiv.org/content/10.64898/2026.10.14.26365516v1.full.pdf) [2](https://assets-eu.researchsquare.com/files/rs-10552860/v1/314cb9ae-3108-4af6-a70e-ba3be6c932f3.pdf?c=1786005822) [3](https://arxiv.org/pdf/2608.25810) [4](https://arxiv.org/pdf/2611.05011)

### 50. PolicyPower: can your data tell two uplift policies apart?

- **Domain:** Causal and uplift modelling. **Difficulty:** Medium. **Type:** Established problem with valuable optimisation opportunities
- **Problem:** Teams choose uplift models by Qini although policy-value differences can be statistically indistinguishable; one study separated 0 of 84 fixed-depth comparisons on Criteo.
- **Solution:** Build a paired, variance-reduced estimator for the difference between two policies, focused on users they treat differently. Add a planner for the sample needed to make a decision.
- **Components:** Cross-fitted outcome models, paired policy-difference estimator, sequential intervals, power planner, simulation checks
- **Roles:** Causal ML engineer, experimentation engineer, growth data scientist
- **Why 2027:** Rewards and marketing budgets need defensible decisions, and 2026 benchmarks exposed the evaluation weakness.
- **Existing work:** UpliftBench, yablochnikovds/uplift-bench, felixxaxs12's capacity-constrained repo, EconML and scikit-uplift.
- **Gap:** They train or compare models; no result offered decision power planning for policy differences.
- **Data:** criteo/criteo-uplift (CC BY-NC-SA 4.0, existence checked); Hillstrom as a second randomised dataset.
- **Compute:** CPU with 32 GB RAM; sampled boosting models.
- **Metric and baseline:** Interval width at verified 95% coverage and users needed to detect a set lift, against unpaired inverse-propensity estimates with bootstrap.
- **Biggest risk:** Paired doubly robust estimation is known statistics, so novelty is modest. The best variance reduction may still not make rare conversions distinguishable.
- **Sources:** [1](https://www.preprints.org/frontend/manuscript/56bc5b3ffefaac6dcf4c518f93da4e7d/download_pub) [2](https://arxiv.org/html/2608.00915) [3](https://github.com/yablochnikovds/uplift-bench) [4](https://github.com/felixxaxs12/budget-constrained-uplift-modelling-and-causal-policy-optimization) [5](https://huggingface.co/datasets/criteo/criteo-uplift)

### 51. RareLeak: release gate for rare groups in linked synthetic tables

- **Domain:** Synthetic data and privacy. **Difficulty:** Hard. **Type:** Emerging engineering challenge
- **Problem:** Average privacy scores can pass while rare customers remain identifiable, and links between tables add evidence for attackers. Filtering them out can destroy the minority signal.
- **Solution:** Attack each rare group using parent and child tables, then regenerate or suppress only failing regions. Report the privacy-utility frontier with confidence limits.
- **Components:** Relational generator, group-wise membership attacks, targeted repair loop, utility tests, CI release gate
- **Roles:** Privacy ML engineer, data platform engineer
- **Why 2027:** New work weakens the case for simple distance checks and shows relational attacks are stronger.
- **Existing work:** FERMI, MIA-EPT and MIDST cover attacks; Risk In Context measures rare-class leakage for foundation-model generators.
- **Gap:** No result combined rare groups, linked tables and automatic repair.
- **Data:** MIDST challenge data (SaTML 2025), multi-table tracks; confirm access and licence before starting.
- **Compute:** T4 for small tabular diffusion models; several shadow models needed.
- **Metric and baseline:** Attack true-positive rate at 1% false positives on rare groups versus minority-class F1, against distance-to-closest-record filtering.
- **Biggest risk:** Rare groups give very wide attack intervals, and repeated repair can overfit the known attack. Passing the gate is not a formal privacy guarantee.
- **Sources:** [1](https://arxiv.org/pdf/2605.11527) [2](https://arxiv.org/pdf/2509.13046) [3](https://arxiv.org/pdf/2507.17066) [4](https://arxiv.org/pdf/2505.01524)

### 52. BytesToDice: federated adapters judged by communication to a clinical target

- **Domain:** Federated learning. **Difficulty:** Hard. **Type:** Partially solved industry problem
- **Problem:** Federated LoRA papers often use simulated clients and report rounds or loss, not bytes needed for the worst hospital to reach a target. Unequal adapter ranks make aggregation biased.
- **Solution:** Allocate adapter rank by each site's marginal gain per byte, and aggregate in a shared low-rank basis. Stop communicating with sites that are better served locally.
- **Components:** Flower simulation, frozen vision encoder, variable-rank adapters, byte accounting, worst-site early stopping
- **Roles:** Federated learning engineer, medical ML engineer
- **Why 2027:** Foundation-model adapters make cross-site training cheaper, but operational cost and worst-site benefit remain poorly reported.
- **Existing work:** FedHL, FLoRA, AdaptiveFedLoRA (medical language models, no visible byte figures), FedSLM and FediLoRA; FLamby supplies natural hospital splits.
- **Gap:** No result evaluated variable-rank vision adapters on FLamby by bytes to worst-site target.
- **Data:** FLamby Fed-ISIC2019; data must be obtained under its own licence because FLamby does not host it.
- **Compute:** One T4 simulating sites sequentially with a small frozen encoder.
- **Metric and baseline:** Megabytes to a target worst-site balanced accuracy, against local-only, pooled training and uniform-rank FedAvg LoRA.
- **Biggest risk:** Frozen features with a local linear head may match the federated result, removing the need for the method. FLamby's visible news stops in 2024, so expect dependency repairs.
- **Sources:** [1](https://github.com/owkin/FLamby) [2](https://arxiv.org/pdf/2505.18494) [3](https://www.medrxiv.org/content/10.64898/2026.01.18.26344237v1.full) [4](https://arxiv.org/pdf/2607.29071)

### 53. SolverSwitch: neural PDE surrogate that knows when to call the solver

- **Domain:** Scientific ML. **Difficulty:** Hard. **Type:** New research direction
- **Problem:** Surrogate error grows silently during rollout and under parameter shift. Running the numerical solver every step removes the speed benefit.
- **Solution:** Estimate local error from cheap residuals and ensemble disagreement, then hand selected time windows back to the solver. Tune the policy to an error cap.
- **Components:** Fourier neural operator, GPU numerical solver, residual estimator, switching controller, shift tests
- **Roles:** Scientific ML engineer, simulation engineer
- **Why 2027:** 2026 work shows in-distribution rankings do not predict stressed performance, so runtime trust matters more than average error.
- **Existing work:** Structure-aware uncertainty for neural operators, DeepFDM, a CAE surrogate pipeline and Latent Generative Solvers.
- **Gap:** The one search on fallback returned no adaptive switching system; a dedicated hybrid-solver literature search is still needed.
- **Data:** PDEBench (cited in the reviewed work), 1D Burgers or a low-resolution 2D task; generate shifted cases with the same solver.
- **Compute:** T4 for a small operator; CPU or GPU solver at low resolution.
- **Metric and baseline:** Wall-clock speedup at 1% and 5% maximum error, against always-solver, a coarser solver and fixed-interval correction.
- **Biggest risk:** On cheap low-resolution problems a coarser numerical solver may be both faster and more accurate. Hybrid-solver prior work probably exists beyond this search.
- **Sources:** [1](https://arxiv.org/pdf/2601.11428) [2](https://arxiv.org/pdf/2507.21269) [3](https://arxiv.org/html/2610.09255v1) [4](https://www.researchgate.net/publication/401912523_Structure-Aware_Epistemic_Uncertainty_Quantification_for_Neural_Operator_PDE_Surrogates) [5](https://arxiv.org/html/2602.11229v1)

### 54. RoadAdd: add new Indian road classes without forgetting old ones

- **Domain:** Continual learning and object detection. **Difficulty:** Hard. **Type:** Existing technology with significant limitations
- **Problem:** A deployed road detector must learn new vehicle types, but full retraining is slow and old images may not be retained. New-class images also contain old objects left unlabelled.
- **Solution:** Freeze a self-supervised backbone, add class-specific detection capacity, and use confidence-filtered pseudo-labels plus a tiny compressed replay memory. Export a size-capped model after each step.
- **Components:** Compact detector, frozen DINOv3-type backbone, pseudo-label filter, bounded replay, ONNX edge export
- **Roles:** Computer vision engineer, autonomous systems engineer, edge AI engineer
- **Why 2027:** Strong small distilled backbones make low-cost updates plausible on edge devices.
- **Existing work:** Latent Distillation for Continual Object Detection at the Edge, DINOSaur for continual anomaly detection, EdgeCrafter and LightlyTrain for static detectors.
- **Gap:** No 2026 continual detection benchmark using these backbones on Indian traffic was found.
- **Data:** DriveIndia (66,986 images, 24 classes) with IDD Detection as fallback; confirm download and label quality.
- **Compute:** T4 on a subset with a frozen backbone; laptop CPU for export tests.
- **Metric and baseline:** Old-class and new-class mAP after four additions per megabyte of replay, against fine-tuning, joint retraining and equal-memory random replay.
- **Biggest risk:** Random replay may beat the added machinery, as it often does in continual anomaly work. A student report dropped DriveIndia over a dataset failure, so inspect it first.
- **Sources:** [1](https://arxiv.org/abs/2507.19912) [2](https://datasetninja.com/idd-detection) [3](https://arxiv.org/pdf/2409.01872) [4](https://arxiv.org/html/2605.24251v1) [5](https://arxiv.org/html/2603.18739) [6](https://ai3011.plaksha.edu.in/Spring%202026/PDFs/Niksh%20Hiremath.pdf)

### 55. FloodTwenty: choose the first 20 radar chips to label in a new region

- **Domain:** Geospatial and self-supervised learning. **Difficulty:** Medium. **Type:** Established problem with valuable optimisation opportunities
- **Problem:** Radar flood models lose accuracy at held-out sites, and responders cannot label hundreds of images. Random choice wastes labels on easy water.
- **Solution:** Select chips by geographic diversity and disagreement between a foundation model and simple radar threshold, then adapt only a small head. Predict whether adaptation has helped before release.
- **Components:** Frozen geospatial encoder, cold-start active selection, small segmentation head, spatial cross-validation, map export
- **Roles:** Geospatial ML engineer, remote sensing scientist
- **Why 2027:** Compact geospatial models exist, so label choice and transfer are the next deployment bottleneck.
- **Existing work:** Prithvi, TerraMind, PANGAEA limited-label tests, Prithvi-CAFE and a 2026 Prithvi distillation paper trained from 252 labelled images.
- **Gap:** These compare models or distil them; which few regional labels to buy was not addressed in visible results.
- **Data:** Sen1Floods11 with leave-region-out splits, Sentinel-1 input only.
- **Compute:** T4 for frozen features and head training.
- **Metric and baseline:** Held-out-region water IoU after 5, 10 and 20 labelled chips, against random selection and a U-Net with the same labels.
- **Biggest risk:** The dataset has few regions, so active-learning differences may vanish across seeds. A radar threshold may remain competitive for open water.
- **Sources:** [1](https://arxiv.org/pdf/2511.01990) [2](https://arxiv.org/pdf/2412.04204) [3](https://arxiv.org/pdf/2609.20441) [4](https://arxiv.org/pdf/2601.02315) [5](https://arxiv.org/pdf/2610.34904)


# Appendix C: sources

"Read" means the page was opened; the rest were seen only as search excerpts.

- [MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers](https://arxiv.org/abs/2508.14925) (2025-08 (v2 2026-09-29 per search); paper; excerpt): 353 tools on 45 live servers; peak attack success 72.8%.
- [Subverting Tool Arguments: Defense-Evading Metadata Poisoning in LLM Agents](https://arxiv.org/html/2611.27041v1) (2026-11; paper; excerpt): Evasive metadata makes commercial detectors unreliable.
- [Labels Are Not Endpoints: Treatment Leakage and Construct Validity in MCP Agent Security Evaluation](https://arxiv.org/pdf/2608.12880) (2026-08; paper; excerpt): Benchmark validity concerns in MCP security (title level).
- [AutoDojo](https://github.com/xhOwenMa/AutoDojo) (not stated; repo; read): MIT adaptive attack harness with six suites and nine defences including CaMeL, DRIFT and Progent.
- [Defeating Prompt Injections by Design](https://arxiv.org/pdf/2503.18813) (2025-03; paper; excerpt): CaMeL capability-based defence.
- [Agent Data Injection Attacks are Realistic Threats to AI Agents](https://arxiv.org/pdf/2607.05120) (2026-07; paper; excerpt): Data injection leaves attack success under most defences.
- [MalSkillBench repository](https://github.com/lxyeternal/MalSkillBench) (not stated; repo; read): 3,944 malicious and 4,000 benign skills; academic use only.
- [MalSkillBench: A Runtime-Verified Benchmark of Malicious Agent Skills](https://arxiv.org/html/2606.07131v1) (2026-06; paper; excerpt): Code injection nearly solved; prompt-injection skills evade detectors.
- [MalSkills: Neuro-symbolic detection of malicious skills](https://arxiv.org/pdf/2603.27204) (2026-03; paper; excerpt): Direct competitor for skill scanning (title level).
- [PyCache Trap: The Inspection-Execution Gap in Agent Skill Scanners](https://arxiv.org/pdf/2610.10612) (2026-10; paper; excerpt): Scanners inspect something different from what executes.
- [Demystifying Detectors Guarding Agent Skill Hubs](https://arxiv.org/pdf/2611.30913) (2026-11; paper; excerpt): Recent study of skill hub detectors (title level).
- [MCP Enterprise-Managed Authorization specification](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) (2026-07-28; docs; excerpt): Stable MCP extension for identity-provider-controlled access.
- [MCP Agent Identity: One Spec Shipped, Three Still Open](https://dev.to/webofmike/mcp-agent-identity-one-spec-shipped-three-still-open-1889) (2026-07; blog; excerpt): Token subject identifies the user, not the agent.
- [Ajar: Measuring Open Privilege in Agent Defenses](https://arxiv.org/html/2609.26900v1) (2026-09; paper; excerpt): Measures excess access remaining under defences.
- [Incomparable Minima in Agent Tool Authorization](https://arxiv.org/pdf/2610.31914) (2026-10; paper; excerpt): A task can have several minimal grants.
- [Progent: Securing AI Agents with Privilege Control](https://arxiv.org/html/2504.11703v3) (2025-04 (v3 date not stated); paper; excerpt): Deterministic per-task tool policies.
- [llm-agent-control-plane](https://github.com/basitalisandhu/llm-agent-control-plane) (not stated; repo; excerpt): Policy enforcement with a Progent comparison on AgentDojo.
- [UndoBench: Separating Task Competence from Recovery Capability in Tool-Using AI Agents](https://arxiv.org/html/2610.05622v1) (2026-10; paper; read): Recovery metrics, code link, and that the pre-checkpoint crash boundary is not evaluated.
- [Idempotency Is Not Recovery](https://arxiv.org/pdf/2611.23353) (2026-11; paper; excerpt): Preventing duplicates does not resolve crash state without reconciliation.
- [Agent Recovery Gone Wrong: Measuring Harm Beyond Duplicate Calls](https://arxiv.org/pdf/2611.31554) (2026-11; paper; excerpt): Repeated-call checks would miss 59% of measured harm.
- [Where Does Exactly-Once Live?](https://arxiv.org/pdf/2609.29095) (2026-09; paper; excerpt): Duplicate side-effect rates by delivery condition.
- [Safe Continuation in LLM Agents](https://arxiv.org/pdf/2612.02524) (2026-12; paper; excerpt): Runtime boundaries for interruptions and lost state.
- [Who&When Pro: Can LLMs Really Attribute Failures in AI Agents?](https://arxiv.org/html/2607.09996) (2026-07; paper; read): 12,326 traces; accuracy falls from 94% to 50% with length.
- [AgenTracer: Who Is Inducing Failure in the LLM Agentic Systems?](https://arxiv.org/pdf/2509.03312) (2025-09; paper; excerpt): A trained 8B tracer can beat larger models.
- [Structural Baselines Matter for Agent Failure Detection and Attribution](https://arxiv.org/html/2610.16661v1) (2026-10; paper; excerpt): Non-LLM structural baseline for attribution.
- [MASPrism: Lightweight Failure Attribution for Multi-Agent](https://arxiv.org/pdf/2605.07509) (2026-05; paper; excerpt): Likelihood-based lightweight attribution, tested on TRAIL.
- [DeFA: Dependency-Guided Failure Attribution for LLM Agents](https://arxiv.org/pdf/2610.01256) (2026-10; paper; excerpt): Closest prior work to dependency-based attribution.
- [On Randomness in Agentic Evals](https://arxiv.org/html/2602.07150) (2026-02; paper; excerpt): Run-to-run variance in agent benchmarks.
- [A Hierarchical Statistical Framework for Evaluating Agent Reliability](https://arxiv.org/pdf/2611.19614v1) (2026-11; paper; excerpt): Unbiased pass^k estimator.
- [AgentAssay paper](https://arxiv.org/pdf/2603.02601) (2026-03; paper; excerpt): Sequential testing for agent regressions.
- [AgentAssay repository](https://github.com/qualixar/agentassay) (not stated; repo; excerpt): Existing SPRT-based agent testing tool.
- [On the Reliability of Computer Use Agents](https://arxiv.org/html/2604.17849) (2026-04; paper; excerpt): Paired repeated-run tests for task-level change.
- [agentfail](https://github.com/SungHyunC/agentfail) (not stated; repo; excerpt): Uses nebius/SWE-agent-trajectories with 80,036 labelled runs.
- [Frozen Judges, Moving Agents](https://arxiv.org/pdf/2609.34198) (2026-09; paper; excerpt): Judge calibration depends on agent version.
- [Who Drifted: the System or the Judge?](https://arxiv.org/pdf/2606.15474) (2026-06; paper; excerpt): Anytime-valid drift attribution.
- [Transport-Safe Evaluation of LLM Agents](https://arxiv.org/pdf/2611.30742) (2026-11; paper; excerpt): Shared judge correction fails across agents.
- [evalstats: Calibrated Inference for Small-Sample AI Evaluation](https://arxiv.org/pdf/2609.35815) (2026-09; paper; excerpt): Existing PPI-based test tooling.
- [MemSecBench](https://arxiv.org/html/2607.27080) (2026-07; paper; read): 310 cases; selective repair 56.1%.
- [MemoryDojo: Benchmarking Poisoning Through LLM Agent Memory](https://arxiv.org/pdf/2611.09721) (2026-11; paper; excerpt): Memory poisoning benchmark exists; the fetched PDF was unreadable, so only title and authors were confirmed.
- [A Survey on Long-Term Memory Security in LLM Agents](https://arxiv.org/pdf/2604.16548) (2026-04; paper; excerpt): Memory attack, defence and governance landscape.
- [AfterDeleteBench](https://arxiv.org/html/2610.31366) (2026-10; paper; read): 55-75% recovery after source deletion; repository link; uncovered surfaces.
- [Always-On Agents: A Survey of Persistent Memory, State, and Governance](https://arxiv.org/pdf/2606.30306) (2026-06; paper; excerpt): No end-to-end privacy test across surfaces was found by its authors.
- [Forget the Lineage](https://arxiv.org/pdf/2611.18133) (2026-11; paper; excerpt): Cryptographic erasure and its over-deletion cost.
- [Governance Decay (ConstraintRot)](https://arxiv.org/html/2606.22528v2) (2026-06; paper; read): Violations 0% to 30% after compaction; pinning fails under impersonation.
- [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/abs/2610.31778) (2026-10; paper; excerpt): Rules vanish more often than build specifications.
- [Do Agents Still Follow the Rules? (ARCBench)](https://arxiv.org/pdf/2611.03223) (2026-11; paper; excerpt): Rule compliance benchmark under compaction.
- [RH-Detect: A Unified Benchmark for Reward Hacking Detection](https://arxiv.org/html/2610.10947) (2026-10; paper; read): 39,804 rows from eleven sources; uneven transfer.
- [TMin](https://arxiv.org/html/2612.04874) (2026-12; paper; excerpt): Open study of reward hacking with academic compute.
- [envaudit](https://github.com/aryanpatel-ctrl/envaudit) (2026-12-14 (audit date); repo; excerpt): Existing audit of 150 hub environments.
- [rl-env-audit](https://github.com/vahit19/rl-env-audit) (2026-10-13 (audit date); repo; excerpt): Existing audit of 60 public environments.
- [Before the Model Learns the Bug: Fuzzing RLVR Verifiers](https://arxiv.org/pdf/2606.01066) (2026-06; paper; excerpt): Verifier fuzzing prior work.
- [RL Environments (Metavert)](https://www.metavert.io/rl-environments) (2026-10; other; excerpt): Hub size above 2,500 using Prime Intellect's number.
- [CORA / Phone-Harm](https://arxiv.org/html/2604.09155) (2026-04; paper; read): 150 harmful and 150 benign GUI tasks with step labels.
- [OS-Harm](https://arxiv.org/html/2506.14866v1) (2025-06-17; paper; excerpt): 150-task computer-use safety benchmark with public code.
- [Control OSWorld](https://arxiv.org/pdf/2610.03818) (2026-10; paper; excerpt): AI control environment for GUI agents.
- [A2ASecBench project page](https://safo-lab.github.io/A2ASecBench/) (2026; other; excerpt): Protocol-aware A2A security benchmark.
- [We Have All the Cards (SecCard)](https://arxiv.org/abs/2611.18887) (2026-11; paper; excerpt): Card manipulation types and text-based validator.
- [A2ABreak: Systematic Security Analysis of the A2A Protocol](https://arxiv.org/pdf/2609.10871) (2026-09; paper; excerpt): A2A security analysis exists (title level).
- [Governance Gaps in Agent Interoperability Protocols](https://arxiv.org/pdf/2606.31498) (2026-06; paper; excerpt): Governance missing from A2A example extensions.
- [HinglishGuard](https://github.com/vaishnavii1709/hinglishguard) (not stated; repo; read): 6,464 parallel rows; direct prompts only.
- [IndicDetX](https://arxiv.org/html/2612.38423) (2026-12; paper; excerpt): Indian-language detection suite including prompt injection.
- [IndicAgent-Shield](https://github.com/mohammedtech121/indicagent-shield-benchmark-studio-) (not stated; repo; excerpt): Existing Indic tool-calling guard with 100 held-out cases.
- [Weights Aren't Enough](https://arxiv.org/html/2612.28778v1) (2026-12; paper; read): Two-stage scanner proposed but unbuilt; adapters not yet released.
- [Detecting Backdoored LoRAs from Weights Alone](https://arxiv.org/html/2602.15195v3) (2026-02 (v3 date not stated); paper; excerpt): Weight-space baseline detector.
- [Token-Level Generalization in LoRA Adapter Backdoors](https://arxiv.org/pdf/2605.30189) (2026-05; paper; excerpt): Behavioural probing favoured over weight statistics.
- [mcp-tool-drift](https://github.com/vru123/mcp-tool-drift) (2026-10-05 (snapshot); repo; read): Real MCP definition drift; tools never called.
- [mcp-contracts](https://github.com/mcp-contracts/mcp-contracts) (not stated; repo; excerpt): Existing MCP schema diff tool.
- [mcp-testbench](https://github.com/mcp-testbench/mcp-testbench) (not stated; repo; excerpt): Existing MCP contract testing and replay.
- [LiveMCPBench](https://arxiv.org/abs/2508.01780) (2025-08; paper; excerpt): 527 tools on 70 servers; retrieval is a main failure source.
- [MCP-Bench](https://arxiv.org/pdf/2508.20453) (2025-08; paper; excerpt): 250 tools on 28 servers with distractors.
- [ToolMATH](https://arxiv.org/pdf/2602.21265) (2026-02; paper; excerpt): Hard distractor tool catalogues.
- [NovaFabric](https://arxiv.org/html/2609.12582) (2026-09; paper; excerpt): Tamper-evident agent evidence; Article 12 export experimental.
- [Governance-as-Code](https://arxiv.org/pdf/2609.20016) (2026-09; paper; excerpt): Article 12 expressed as seven checks.
- [No Decision Without a Record](https://arxiv.org/pdf/2611.40782) (2026-11; paper; excerpt): Likely overlap on evidence completeness (title level).
- [LLM Agents Can Easily Tamper With Their Own Traces](https://arxiv.org/pdf/2609.30266) (2026-09; paper; excerpt): Trace tampering threat (title level).
- [Audit Logging for AI Agents](https://mojoauth.com/blog/audit-logging-for-ai-agents-what-to-capture) (2026-08; blog; excerpt): Vendor check that OTel conventions lack approval fields.
- [EU AI Act high-risk obligations delayed to December 2027](https://obligara.com/news/2026-11-13-eu-ai-act-digital-omnibus-delay) (2026-11-13; blog; excerpt): Secondary report of the 2 December 2027 date.
- [EU AI Act timeline for Indian companies](https://grc.radiatus.com/blog/iso-42001-eu-ai-act-timeline) (not stated; blog; excerpt): Secondary claim of 13 May 2027 for main DPDP duties.
- [Wipro Agentic AI Security Engineer / AI Security Specialist](https://www.topgenaijobs.com/jobs/agentic-ai-security-engineer-ai-security-at-wipro-limited-in-bengaluru-qflijv) (2026-10-10; job; excerpt): Indian demand for agent guardrails and red teaming, at roughly 8-14 years' experience.
- [TransUnion Advisor - AI Security Engineer](https://builtinbengaluru.in/job/advisor-ai-security-engineer/10715010) (not stated (about 129 days old); job; excerpt): Bengaluru role covering guardrails, agent execution and threat modelling.
- [GlobalLogic AI Engineer](https://jobfound.org/job/globallogic-is-hiring-for-ai-engineer-bangalore-chennai-hyderabad-nagpur-noida-pune-india-hybrid-india-19-december-2026) (2026-12-19; job; excerpt): Asks for tracing, golden-dataset regression tests and MCP servers.
- [Shuru AI Engineer](https://jobpilot.suxrobgm.net/jobs/ai-engineer-at-shuru-f60378) (2026-10-24 (first seen); job; excerpt): Asks for agent regression testing.
- [Discover Dollar AI Engineer Intern](https://jobs.techstars.com/companies/discover-dollar/jobs/96407049-ai-engineer-intern) (2026-10-09; job; excerpt): Entry-level role with MCP, tracing and evaluation datasets.
- [TraceLab repository](https://github.com/uw-syfi/TraceLab) (not stated; repo; read): 357,161 LLM rounds and 432,510 tool records, CC BY 4.0, as JSONL and DuckDB
- [TraceLab: Characterizing Coding Agent Workloads for LLM Serving](https://arxiv.org/pdf/2606.30560) (2026-06; paper; excerpt): Older traces lack agent session and step structure
- [When Fancy Eviction Fails](https://arxiv.org/abs/2609.28870) (2026-09-24; paper; read): LRU is robust among 14 policies but below Belady; traces and simulator released
- [Coordinated KV Cache Residency and Adaptive Prefix Eviction](https://arxiv.org/abs/2612.16206) (2026-12; paper; excerpt): Agent-focused KV residency and eviction in vLLM
- [When Cache Pressure Becomes a Trap: Metastability in Agent Serving](https://arxiv.org/pdf/2611.02543) (2026-11; paper; excerpt): Title-level evidence that cache-driven metastability is studied
- [CacheTTL](https://arxiv.org/html/2511.02230v4) (2025-11, v4 2026-05; paper; excerpt): Time-to-live pinning of KV cache across tool calls
- [Prefix-Route](https://github.com/varunvarmaakhil-lgtm/Prefix-Route) (2026; repo; excerpt): Open multi-replica simulator and routing policies
- [How Are Multi-Adapter LLM Serving Systems Evaluated?](https://arxiv.org/abs/2611.35270) (2026-11-25; paper; read): No public trace with adapter IDs; ambiguous vLLM baselines; census of 7,051 adapters
- [ELORA](https://www.cse.ust.hk/~weiwa/papers/elora-hpca26.pdf) (2026; paper; excerpt): Joint LoRA and KV cache management
- [M-LoRA](https://ijcai.org/proceedings/2026/502) (2026; paper; excerpt): Memory-aware single-GPU multi-LoRA scheduler
- [Data Driven Optimization of GPU efficiency for Distributed LLM-Adapter Serving](https://arxiv.org/pdf/2602.24044) (2026-02; paper; excerpt): vLLM adapter slots sized to one maximum waste memory
- [82 A100 vLLM speculative decoding runs](https://huggingface.co/blog/ZuhalSicim/speculative-decoding-under-load-a100) (not stated; blog; excerpt): EAGLE-3 k=3 speedup fell from 2.03x to 0.94x as concurrency rose
- [Speculative Decoding in vLLM: when drafting pays](https://dev.to/danielsamfdo/speculative-decoding-in-vllm-eagle-mtp-and-draft-models-when-drafting-pays-and-when-it-costs-33pl) (not stated; blog; excerpt): Acceptance metrics are defined differently
- [LK Losses](https://arxiv.org/html/2602.23881v1) (2026-02; paper; excerpt): Direct acceptance optimisation for drafters
- [TreeGraft](https://arxiv.org/pdf/2608.26112) (2026-08; paper; excerpt): Adaptive multi-drafter speculation (title only)
- [llama.cpp RFC #28248: persistent expert slot pool](https://github.com/ggml-org/llama.cpp/discussions/28248) (2026-09; repo; read): RFC, not merged in the thread read; SSD tier listed as future work; mixed test results
- [180B Parameters, 32GB of RAM](https://huggingface.co/blog/moe-expert-streaming) (about 2026-11; blog; excerpt): Expert streaming from SSD when a model exceeds RAM
- [Bevy: interleaving concurrent requests for MoE offloading](https://arxiv.org/pdf/2611.04794) (2026-11; paper; excerpt): Prefetching and caching can interfere
- [llama-moe-cache](https://github.com/ongunm/llama-moe-cache) (not stated; repo; excerpt): Existing VRAM expert cache with prefetch
- [AMD Ryzen AI NPUs useful under Linux for LLMs](https://www.phoronix.com/news/AMD-Ryzen-AI-NPUs-Linux-LLMs) (2026-03; blog; excerpt): XDNA2 Linux LLM support
- [Run an LLM on Your Laptop's NPU](https://localaimaster.com/blog/run-llm-on-npu) (about 2026-12; blog; excerpt): FastFlowLM does not support XDNA1 parts
- [open-xdna FAQ](https://github.com/Scottcjn/open-xdna/blob/main/FAQ.md) (not stated; repo; excerpt): 8840HS is XDNA1 and full LLMs are not supported there
- [XGrammar-2](https://arxiv.org/html/2601.04426v2) (2026-01; paper; excerpt): Dynamic structured generation; evaluated on JSONSchemaBench
- [DConstrain](https://arxiv.org/pdf/2610.30920) (2026-10; paper; excerpt): XGrammar 0.2.8 accepted invalid JSON on 124 of 305 targeted schemas
- [GRID](https://arxiv.org/pdf/2607.11951) (2026-07; paper; excerpt): Engine comparison on a 315-schema MaskBench sample
- [Does Quantization Break Tool-Calling?](https://dev.to/happynood/does-quantization-break-tool-calling-i-measured-it-on-a-4gb-laptop-gpu-bfcl-3-seeds-bootstrap-185l) (not stated; blog; excerpt): BFCL damage at Q4_K_M varies by model family
- [slm-agents-paper](https://github.com/ray-singh/slm-agents-paper) (not stated; repo; excerpt): Multi-turn BFCL on quantised small models
- [The Uneven Impact of Post-Training Quantization in Machine Translation](https://arxiv.org/pdf/2508.20893) (2025-08; paper; excerpt): Low-resource Indic languages hit hardest; calibration language mattered little at Q4_K_M
- [Alignment Collapse Under KV Cache Quantization](https://arxiv.org/pdf/2606.09864) (2026-06; paper; excerpt): Paired refusal flips under KV quantisation
- [CacheBlend](https://arxiv.org/pdf/2405.16444) (2024-05; paper; excerpt): Non-prefix KV reuse with selective recompute
- [KVFocus](https://arxiv.org/pdf/2611.36349) (2026-11; paper; excerpt): Token-risk score for selective reuse
- [SAFE-KV](https://arxiv.org/pdf/2610.15186) (2026-10; paper; excerpt): Behaviour-preserving non-prefix reuse
- [KV-Repurpose](https://arxiv.org/pdf/2610.13060) (2026-10; paper; excerpt): Testbed for non-prefix KV reuse
- [HijackKV](https://arxiv.org/html/2607.19957v1) (2026-07; paper; excerpt): Security threat in position-independent reuse
- [fast-plaid](https://github.com/lightonai/fast-plaid) (not stated; repo; excerpt): Multi-vector engine with update and delete
- [fast-plaid releases](https://github.com/lightonai/fast-plaid/releases) (not stated; repo; excerpt): Centroid expansion since 1.4.1 and a delete bug fixed in 1.4.2
- [PLAID SHIRTTT](https://arxiv.org/html/2405.00975) (2024-05; paper; excerpt): Hierarchical sharding for streaming late interaction
- [FLINT](https://arxiv.org/pdf/2610.27273) (2026-10; paper; excerpt): Fixed-budget late interaction
- [Drift-Adapter](https://arxiv.org/abs/2509.23471) (2025-09; paper; excerpt): Query mapping into an old embedding index
- [When the Bill Falls](https://arxiv.org/pdf/2611.20702) (2026-11; paper; excerpt): Cost model and strategy comparison for migration
- [ResGraph](https://arxiv.org/pdf/2609.23036) (2026-09; paper; excerpt): Graph index migration (title only)
- [isotrieve 0.4.0](https://pypi.org/project/isotrieve/0.4.0/) (not stated; repo; excerpt): In-place vector mapping with gate and rollback
- [HoH benchmark paper](https://aclanthology.org/2025.acl-long.301.pdf) (2025; paper; excerpt): Dynamic QA with labelled outdated evidence
- [HoH repository](https://github.com/0russwest0/HoH) (not stated; repo; excerpt): Repository for HoH
- [Chronos repository](https://github.com/hbing-l/chronos) (not stated; repo; excerpt): Repository for the continuous knowledge drift benchmark
- [RAG or Learning?](https://arxiv.org/html/2604.05096) (2026-04; paper; excerpt): Dated-document benchmark and graph retriever baseline
- [Temporal-Validity-Aware-RAG](https://github.com/Yeluri-Nakshatra/Temporal-Validity-Aware-RAG) (not stated; repo; excerpt): TempRev set and an existing validity-aware system
- [VersionRAG](https://arxiv.org/pdf/2510.08109) (2025-10; paper; excerpt): Version-aware retrieval
- [Temporal Validity in Retrieval Memory (MemStrata)](https://www.alphaxiv.org/audio/2606.26511) (2026-06; paper; excerpt): Authors report 15-40% stale answers for plain RAG
- [pgvector-filtered-recall](https://github.com/OmkarPalika/pgvector-filtered-recall) (not stated; repo; excerpt): HNSW recall collapse under selective filters
- [RACORN](https://arxiv.org/pdf/2607.00768) (2026-07; paper; excerpt): Filtered search at extreme selectivity
- [Qdrant: What ACORN Fixes](https://qdrant.tech/articles/filtered-vector-search-acorn/) (2026-08; blog; excerpt): Vendor comparison of filtered graph search
- [Verifier-Truth Gap](https://arxiv.org/html/2612.20932v1) (2026-12; paper; excerpt): 131 of 343 MBPP+ problems exploitable under base tests
- [Fuzzing RLVR Verifiers](https://arxiv.org/html/2606.01066v1) (2026-06; paper; excerpt): Prototype fuzzing of reward checkers
- [Audit Where Hacks Pay](https://arxiv.org/pdf/2610.35716) (2026-10; paper; excerpt): Budgeted strong-verifier audits in GRPO
- [mini-rlvr](https://github.com/siddBhandari/mini-rlvr) (not stated; repo; excerpt): Small code-RL environment that found no deliberate hacks
- [Byte-Prefix Marginalization](https://arxiv.org/html/2607.22334) (2026-07; paper; excerpt): Cross-tokenizer distillation with a 2B student
- [Breaking the Tokenizer Barrier](https://arxiv.org/html/2606.09456v1) (2026-06; paper; excerpt): Chunk-aligned cross-family distillation
- [OPRD](https://arxiv.org/html/2606.06021) (2026-06; paper; excerpt): Representation-level on-policy distillation
- [Rethinking Cross-Tokenizer On-Policy Distillation](https://arxiv.org/pdf/2610.08448) (2026-10; paper; excerpt): Supervision reliability; cites KDFlow baselines
- [On-Policy Distillation for Vehicle Motion Planning](https://arxiv.org/html/2604.07944) (2026-04; paper; excerpt): A TRL GKD recipe for Qwen3-1.7B
- [judgekit](https://github.com/abdulmunimjemal/judgekit) (not stated; repo; excerpt): Judge calibration, PPI++ and drift tool
- [judgekit PR #26](https://github.com/abdulmunimjemal/judgekit/pull/26) (not stated; repo; excerpt): Example using MT-Bench human judgments
- [LLM-judge-reporting](https://github.com/UW-Madison-Lee-Lab/LLM-judge-reporting) (not stated; repo; excerpt): Bias correction, intervals and adaptive calibration allocation
- [Log Probability Tracking of LLM APIs](https://proceedings.iclr.cc/paper_files/paper/2026/file/f1dbffb9077434652756f1c39056bec6-Paper-Conference.pdf) (2026; paper; excerpt): Change detection from one token's logprobs
- [TRAIL](https://arxiv.org/html/2505.08638v2) (2025-05; paper; excerpt): 148 annotated OpenTelemetry agent traces
- [AgentDebugX](https://arxiv.org/html/2607.18754v1) (2026-07; paper; excerpt): Open toolkit for agent failure attribution
- [Log Analysis for LLM-Based Agents survey](https://arxiv.org/pdf/2611.23281) (2026-11; paper; excerpt): Index of failure-diagnosis datasets
- [Trace Sampling 2.0](https://arxiv.org/pdf/2509.13852) (2025-09; paper; excerpt): Span-level microservice trace sampling
- [Gleaner](https://arxiv.org/pdf/2604.16810) (2026-04; paper; excerpt): Online microservice trace sampler
- [Ineffective Occupancy in Heterogeneous GPU Clusters](https://arxiv.org/html/2610.25066v1) (2026-10; paper; read): cluster-trace-gpu-v2026, readiness baselines and stated limitations
- [Alibaba clusterdata](https://github.com/alibaba/clusterdata) (not stated; repo; excerpt): Named by the paper as the trace host
- [gpu-ras](https://github.com/liaobin665/gpu-ras) (not stated; repo; excerpt): Named by the paper as its analysis code
- [From Detection to Recovery: 504 GPUs](https://arxiv.org/pdf/2605.09370) (2026-05; paper; excerpt): Failure and recovery analysis in LLM pre-training
- [MGraph](https://arxiv.org/pdf/2612.11421) (2026-12; paper; excerpt): Root-cause diagnosis for large training
- [Feature stores and training-serving skew](https://cloudmash.dev/learn/ml/mlops-and-production-ml/feature-stores-and-training-serving-skew/) (not stated; blog; excerpt): Skew can shift risk scores while AUC barely moves
- [Feast operations guide](https://labhub.hopto.org/blog/ai-platform/2026-03-07-ai-platform-feast-feature-store-real-time-serving?lang=en) (2026-03-07; blog; excerpt): Distribution-based skew checks with Feast
- [fail-loud-fail-early](https://github.com/Shahzeb-DataEngineer/fail-loud-fail-early) (not stated; repo; excerpt): Fault-injection benchmark on NYC taxi, Citibike and retail data
- [PrismaDV](https://arxiv.org/pdf/2604.21765) (2026-04; paper; excerpt): Task-aware data unit tests (title level)
- [CURED](https://arxiv.org/pdf/2607.20140) (2026-07; paper; excerpt): Tabular error simulation and repair; cites tab_err
- [inference-fleet-sim](https://arxiv.org/pdf/2603.16054) (2026-03; paper; excerpt): Queueing-based LLM fleet planner
- [gpu-scheduling-paper](https://github.com/OSir-IDE/gpu-scheduling-paper) (not stated; repo; excerpt): Combines Vidur profiles with Chutes, BurstGPT and Azure traces
- [BurstGPT](https://www.researchgate.net/publication/394259981_BurstGPT_A_Real-World_Workload_Dataset_to_Optimize_LLM_Serving_Systems) (2025; paper; excerpt): Public LLM request workload
- [AI Inference Engineer, FlexAI via Flexiple](https://freehire.me/jobs/ai-inference-engineer-flexiple-ck26mags) (2026-12-21; job; excerpt): Bengaluru role asking for vLLM, KV-cache reuse, low-precision and speculative decoding; two years' minimum experience
- [Inference Optimization Engineer, QuickHyre](https://quickhyre.ai/jobs/4adff402-0ad8-411d-9156-e2b9cc5c9597) (not stated; job; excerpt): Bengaluru role covering vLLM, TensorRT-LLM, quantisation and distillation
- [Indic DiarBench](https://arxiv.org/html/2607.23808) (2026-07; paper; read): Public 22-language diarization and ASR benchmark; best tested DER 16.0%, cpWER 38.8%; overlap linked to error.
- [Layerwise-AML](https://github.com/Vineel12/Layerwise-AML) (not stated; repo; read): Batch-style AML pipeline; graph features plus XGBoost beat its GNN; 1-day label delay for watchlist features.
- [FLamby](https://github.com/owkin/FLamby) (not stated; repo; read): Seven federated healthcare datasets; does not host data; visible news ends June 2024.
- [Do Inference Optimisations Survive the Closed Loop?](https://arxiv.org/abs/2611.36267) (2026-11; paper; read): Abstract: schedule change cut episode time 68.6%; no quantized setup beat FP16 on Jetson; async control not validated.
- [Adapt to the Light, Not to the Defects](https://arxiv.org/abs/2612.09701) (2026-12; paper; read): Abstract: threshold recalibration cuts false positives but raises misses to 70.0% on real light shift; no quantization coverage.
- [Chronos-2: From Univariate to Universal Forecasting](https://arxiv.org/pdf/2510.15821) (2025-10; paper; excerpt): Covariate-capable forecasting foundation model.
- [CovNovBench](https://arxiv.org/pdf/2611.33732) (2026-11; paper; excerpt): Excerpt: errors rise when future treatments are novel.
- [Foundations without Fundamentals](https://arxiv.org/pdf/2610.02058) (2026-10; paper; excerpt): Excerpt: aggregate scores can hide unused covariates.
- [FETS Benchmark](https://arxiv.org/pdf/2604.22328) (2026-04; paper; excerpt): Energy forecasting benchmark; notes missing tuned-tree baselines elsewhere.
- [fev_datasets](https://huggingface.co/datasets/autogluon/fev_datasets) (2026-10-21 (updated); docs; excerpt): Forecast datasets with covariates exist; metadata checked through the Hub tool.
- [TabPFN-2.5](https://arxiv.org/pdf/2511.08667) (2025-11; paper; excerpt): Distillation into MLP or tree students.
- [TabPFN-3: Technical Report](https://arxiv.org/pdf/2605.13986) (2026-05; report; excerpt): Vendor latency claims and reuse of distillation.
- [TabReD](https://research.yandex.com/datasets/TabReD) (not stated; docs; excerpt): Eight industrial tabular datasets with time-ordered splits.
- [LiveKit eot-bench](https://github.com/livekit/eot-bench) (not stated; repo; excerpt): End-of-turn benchmark including Hindi.
- [eot-bench-data](https://huggingface.co/datasets/livekit/eot-bench-data) (2026-11-13 (updated); docs; excerpt): Public sample of up to 400 turns per language, CC BY 4.0; metadata checked through the Hub tool.
- [hinglish-turn-detector](https://github.com/keshav-077/hinglish-turn-detector) (not stated; repo; excerpt): Excerpt: Hindi false cut-offs 11.44% versus English 3.62%.
- [Benchmark Gains in End-of-Turn Detection Only Partly Transfer](https://arxiv.org/pdf/2612.17185) (2026-12; paper; excerpt): Title-level claim only; body not read.
- [Indic-CodecFake meets SATYAM](https://arxiv.org/html/2604.19949v1) (2026-04; paper; excerpt): Excerpt: older codec-fake detectors transfer badly to Indic data.
- [IndicSynth](https://huggingface.co/datasets/vdivyasharma/IndicSynth) (2026-01-12 (updated); docs; excerpt): 12-language synthetic speech dataset exists, CC BY-NC 4.0; metadata checked through the Hub tool.
- [Cross-Lingual Audio Deepfake Detection](https://github.com/AbhishekYadav410/Cross-Lingual-Audio-Deepfake-Detection) (2026; repo; excerpt): Existing tests across 16 Indian languages and lossy compression.
- [Sarvam Indic OCR Bench](https://huggingface.co/datasets/sarvamai/indic-ocr-bench) (2026-09-21 (updated); docs; excerpt): 6,909 Indic OCR text blocks, Apache-2.0; metadata checked through the Hub tool.
- [Sarvam Vision 2.1](https://www.sarvam.ai/blogs/sarvam-vision-2-1) (2026-09; blog; excerpt): Vendor OCR scores and weak languages.
- [Confidence-Gated Extraction of Handwritten Bengali Land Records](https://arxiv.org/pdf/2611.38024) (2026-11; paper; excerpt): Closest confidence-gating prior work by title; body not read.
- [GRID: Generative Recommendation with Semantic IDs](https://arxiv.org/pdf/2507.22224) (2025-07; paper; excerpt): Open semantic-ID research framework.
- [Purely Semantic Indexing](https://arxiv.org/pdf/2509.16446) (2025-09; paper; excerpt): Cold-start weakness and proposed indexing fix.
- [Amazon Reviews 2023](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023) (2024-12-08 (updated); docs; excerpt): Timestamped recommendation dataset exists; metadata checked through the Hub tool.
- [Auditing fraud-specific edge features](https://arxiv.org/pdf/2605.18913) (2026-05; paper; excerpt): Excerpt: HI-Small label rate jumps after 10 September, breaking naive time splits.
- [ShiftBench](https://arxiv.org/html/2612.00491v1) (2026-12; paper; excerpt): Fixed thresholds weaken under industrial image shift.
- [SPARC](https://arxiv.org/pdf/2608.18585) (2026-08; paper; excerpt): Few-shot calibration for shifted industrial anomaly detection.
- [Ryzen AI 1.7 documentation](https://ryzenai.docs.amd.com/_/downloads/en/1.7/pdf/) (2026-03-27; docs; excerpt): INT8 CNN path and CPU fallback; 8840HS support not confirmed.
- [Understanding Asynchronous Inference Methods for VLAs](https://arxiv.org/html/2605.08168v1) (2026-05; paper; excerpt): Async method comparison using SmolVLA and LIBERO.
- [LIBERO demonstrations](https://huggingface.co/datasets/HuggingFaceVLA/libero) (2025-09-30 (updated); docs; excerpt): 1,693 episodes across 40 tasks; metadata checked through the Hub tool.
- [SimpleStream](https://github.com/EvolvingLMMs-Lab/SimpleStream) (2026; repo; excerpt): Four-recent-frame streaming baseline and its reported benchmark scores.
- [IndiaWeatherBench](https://huggingface.co/datasets/tungnd/IndiaWeatherBench) (2025-09-07 (updated); docs; excerpt): IMDAA-based regional weather dataset exists; metadata checked through the Hub tool.
- [MonsoonScale](https://github.com/pooniahemant/MonsoonScale) (not stated; repo; excerpt): Existing Indian monsoon rainfall downscaling project.
- [Calibration under Cross-Dataset Shift, chest radiographs](https://www.medrxiv.org/content/10.64898/2026.10.14.26365516v1.full.pdf) (2026-10; paper; excerpt): Excerpt: entropy deferral behaves differently after dataset shift.
- [CXR-LT 2026 Challenge](https://arxiv.org/pdf/2604.15555) (2026-04; paper; excerpt): Calibration and cross-centre generalisation remain open.
- [Criteo uplift manuscript](https://www.preprints.org/frontend/manuscript/56bc5b3ffefaac6dcf4c518f93da4e7d/download_pub) (not stated; paper; excerpt): Excerpt: 0 of 84 fixed-depth policy comparisons were distinguishable.
- [UpliftBench](https://arxiv.org/html/2608.00915) (2026-08; paper; excerpt): Winning uplift model depends on targeting depth.
- [Criteo Uplift dataset](https://huggingface.co/datasets/criteo/criteo-uplift) (2024-06-12 (updated); docs; excerpt): Public uplift data exists, CC BY-NC-SA 4.0; metadata checked through the Hub tool.
- [FERMI](https://arxiv.org/pdf/2605.11527) (2026-05; paper; excerpt): Relational information strengthens membership attacks on tabular diffusion.
- [Risk In Context](https://arxiv.org/pdf/2507.17066) (2025-07; paper; excerpt): Rare-class leakage study for foundation-model generators.
- [FedHL](https://arxiv.org/pdf/2505.18494) (2025-05; paper; excerpt): Existing heterogeneous-rank federated LoRA method, by title.
- [Diagnosing Failure Modes of Neural Operators](https://arxiv.org/pdf/2601.11428) (2026-01; paper; excerpt): In-distribution leaders can lose their advantage under shift.
- [DriveIndia](https://arxiv.org/abs/2507.19912) (2025-07; paper; excerpt): 66,986 images and 24 classes of Indian traffic.
- [Latent Distillation for Continual Object Detection at the Edge](https://arxiv.org/pdf/2409.01872) (2024-09; paper; excerpt): Direct prior work on edge continual detection, by title.
- [Assessing Geo-Foundational Models for Flood Mapping](https://arxiv.org/pdf/2511.01990) (2025-11; paper; excerpt): Prithvi Sentinel-1 mIoU falls at held-out sites.
- [Distilling a Geospatial Foundation Model into Compact Segmenters](https://arxiv.org/pdf/2609.20441) (2026-09; paper; excerpt): Compact Prithvi distillation already exists.
- [Sarvam ML Engineer, Vision](https://www.sarvam.ai/careers/jobs/282019f4-f86b-4fe0-a643-bbac0cd8a751) (2026-04-17; job; excerpt): Search excerpt shows a Bengaluru vision-language role; the page failed to load when fetched.
- [Razorpay ML Engineer listing](https://careerjump.co.in/careers/ml-engineer-razorpay-bengaluru) (2026-07-17; job; excerpt): Third-party listing: fraud, credit risk and personalisation; minimum 6 years.
- [India applied AI jobs roundup](https://blog.contextvidhya.com/applied-ai-jobs-of-the-week-india-top-10-2026-11-05/) (2026-11-05; job; excerpt): Lists a PhonePe conversational and voice agents staff ML role.
- [Sigmoid - DataOps / MLOps Engineer II](https://job-boards.greenhouse.io/sigmoid/jobs/8936127002) (not stated; job; read): Full MLOps/LLMOps tool list for a 4-5 year Bengaluru role
- [Databricks - AI Engineer, AI FDE](https://www.databricks.com/company/careers/professional-services-operations/ai-engineer-ai-fde-8878948002) (not stated; job; read): Requirements for a Bengaluru applied GenAI role
- [AI/ML Engineer Salary in India 2026 - Instahyre Resources](https://resources.instahyre.com/blog/ai-engineer-salary-in-india/) (2026; blog; excerpt): GenAI bands: fresher 12-22, 2-3 years 26-45, 5 years 50-80 LPA
- [AI Engineer Salary in India (2026) - Taggd](https://taggd.in/blogs/ai-engineer-salary/) (2026; blog; excerpt): GenAI bands 8-12, 18-35, 35-60 LPA; 20-40% GenAI/MLOps premium claim
- [AI / ML Engineer Salary in India 2026, by Experience - Switchly](https://www.switchly.in/ai-ml-engineer-salary-india) (2026; blog; excerpt): Product-company bands 8-14, 16-30, 30-60 LPA
- [AI/ML Engineer Salary in India 2026 - Backprop](https://backprop.site/ai-engineer-salary-india) (2026; blog; excerpt): Bands 5-8, 12-25, 25-50 LPA
- [AI Engineer Salary in India 2026 - CloudThat](https://www.cloudthat.com/resources/blog/ai-engineer-salary-in-india) (2026; blog; excerpt): Fresher 5-12, 3-6 years 12-25 LPA; services versus product split
- [A Detailed Guide to AI Engineer Salary in India (2026) - Imarticus](https://imarticus.org/blog/ai-engineer-salary/) (2026; blog; excerpt): Fresher 5-9, 7-10 years 25-50 LPA
- [Machine Learning Engineer Salary in India 2026 - ResumeVera](https://resumevera.com/in/salary-guide/machine-learning-engineer) (2026; blog; excerpt): GenAI/LLM fresher 15-25 LPA
- [Razorpay Machine Learning Engineer - MyInternships](https://myinternships.in/jobs/razorpay-machine-learning-engineer-bengaluru-d43722) (deadline 2026-10-02; job; excerpt): 0-2 years listed at 6-12 LPA (aggregator)
- [AI and watsonx - IBM India careers](https://www.ibm.com/in-en/careers/ai-and-watsonx) (not stated; other; excerpt): Only IBM India result; no posting requirements
- [Deloitte - Consultant AI Engineer (Tax)](https://usijobs.deloitte.com/en_US/careersUSI/JobDetail/USI-EH-26-Tax-TTC-AI-Engineer-Consultant-AI-Engineer/330215) (not stated; job; excerpt): Example of a 60% marks and full-time degree filter; 2-4 years
