# AI/ML project discovery for 2027

Researched 24 December 2026. Full details of 51 trends, 55 projects and 231 sources are in [appendix.md](appendix.md).

**How far to trust this.** 24 of the 231 sources were opened; the rest were seen as search excerpts. Only 11 job postings
were read in full. "Gap" means not found in a few searches, not proof that nobody has done it. Nothing here guarantees a job or salary.

## 1. Landscape: ten promising areas
1. Agent reliability: crashes, retries and side effects.
2. Agent evaluation with sound statistics.
3. Agent security: tool poisoning, permissions, memory.
4. LLM inference: KV cache, speculative decoding, multi-LoRA. Strong demand, very crowded research.
5. Quantisation judged by behaviour, not average accuracy.
6. Observability and failure attribution for agent traces.
7. Retrieval that respects time and permissions.
8. Indian-language speech, documents and safety.
9. Fraud and risk ML under delayed, selective labels.
10. Foundation models for tables and time series, now a deployment problem.

## 2. Hiring evidence
- 39 India-focused postings, mostly excerpts: agents 12, Python 10, RAG 7, cloud 7, inference serving 7, PyTorch 6,
  evaluation 5, fine-tuning 5, Kubernetes 5, Spark 4, MCP 3. These are minimum counts.
- 9 more read in full (5 from Sarvam): LLM work 8, Python 6, agents 5, evaluation 3.
- Most ask for 2-5 years. Few entry-level postings were found.
- Pay: sources conflict. 12-25 LPA looks like the upper fresher range; 40-60 LPA is usually senior.
- Not covered: Accenture, Freshworks, IBM, Hugging Face and Meta (no usable posting found, or barely searched).

## 3. Top 20, scored
Scores (out of 10 per criterion, weighted to 100) are my judgement, not measurements. "Narrowed" means a reviewer tried to
refute the idea and only a smaller version survived. "Not checked" ideas had no such review and could not be flagships.

| Rank | Project (catalogue no.) | Depth | Hiring | Differentiation | Feasibility | Score | Review | Roles |
|---|---|---|---|---|---|---|---|---|
| 1 | KillPoint: crash-and-resume harness (#1) | 9 | 8 | 6 | 8 | 79.0 | narrowed | Agentic AI, AI platform, LLMOps |
| 2 | LateLabel AML: fraud alerts with late labels (#44) | 8 | 8 | 6 | 9 | 77.5 | narrowed | ML engineer, fraud/risk ML, MLOps |
| 3 | DriftImpact: which MCP updates break agents (#2) | 7 | 8 | 7 | 6 | 74.5 | narrowed | Agentic AI, AI evaluation |
| 4 | RevokeBench: vector search under access changes (#29) | 8 | 7 | 7 | 8 | 74.5 | not checked | Search, AI platform |
| 5 | MemRepair: rollback of poisoned agent memory (#9) | 8 | 7 | 7 | 6 | 72.0 | not checked | Agent security, AI platform |
| 6 | EvidenceSampler: agent trace sampling (#32) | 7 | 7 | 7 | 7 | 71.5 | not checked | LLMOps, observability |
| 7 | IndicQuantGate: Hindi tool calls after quantisation (#24) | 6 | 8 | 6 | 8 | 70.5 | narrowed | LLM engineer, edge AI |
| 8 | PauseSafe: turn-ending calibration (#40) | 6 | 7 | 6 | 8 | 70.0 | narrowed | Speech ML, real-time inference |
| 9 | LongTrace Locator: failure localisation (#5) | 8 | 7 | 5 | 5 | 69.0 | narrowed | LLMOps, AI evaluation |
| 10 | PairStop: sequential release gate (#13) | 7 | 6 | 6 | 8 | 68.0 | not checked | Evaluation, data science |
| 11 | RuleChannel: rules that survive compaction (#8) | 6 | 8 | 5 | 7 | 68.0 | not checked | Agentic AI |
| 12 | TimeLeakCheck: leakage tests for features (#34) | 6 | 7 | 6 | 9 | 68.0 | not checked | MLOps, ML engineer |
| 13 | CodeMixGuard: Hinglish indirect injection (#3) | 7 | 7 | 6 | 5 | 67.5 | narrowed | AI security, NLP |
| 14 | BiTempIndex: two-time-axis retrieval (#28) | 7 | 7 | 5 | 7 | 67.5 | narrowed | Retrieval, AI engineer |
| 15 | AdapterTrace: multi-LoRA workloads (#20) | 7 | 7 | 5 | 7 | 67.0 | narrowed | Inference, ML platform |
| 16 | NoToolFits: abstaining in tool catalogues (#16) | 6 | 7 | 6 | 7 | 67.0 | not checked | Agentic AI, ranking |
| 17 | QuantShift: INT8 and defect thresholds (#45) | 6 | 6 | 7 | 8 | 67.0 | not checked | Computer vision, edge AI |
| 18 | FewShotSim: serving simulator calibration (#36) | 8 | 7 | 5 | 6 | 67.0 | not checked | AI infrastructure |
| 19 | CovariateGate: trusting forecast covariates (#37) | 6 | 7 | 6 | 8 | 66.5 | not checked | Applied ML, forecasting |
| 20 | SchemaFuzz: structured-decoding bugs (#23) | 8 | 5 | 4 | 8 | 63.0 | narrowed | Inference, AI reliability |

Refuted: ThrashGuard (#19), SpecGovernor (#21) and VerifierForge (#30). Recent papers or tools already do them.

## 4. Five flagship candidates
| Project | Strength | Weakness |
|---|---|---|
| KillPoint | Outcome read exactly from a database; no GPU needed for the core | Old mechanisms; little model training |
| LateLabel AML | Production-style classical ML; CPU only | Fully simulated data; close prior paper |
| DriftImpact | Timely MCP problem | Tasks must be written by hand; may find too few harmful changes |
| IndicQuantGate | Relevant to Indian products; quick | Result may be "no difference" |
| PauseSafe | Real need in voice agents | Small test set; labels cannot be checked here |

## 5. Recommendation
Build **KillPoint**. The council chose it unanimously: [COUNCIL.md](COUNCIL.md). Scope and limits: [DESIGN.md](../DESIGN.md).
