# EngineAI Brain decision profile (ratified pilot v0.1, not new authority)

Ratified by Joe on 30 December 2026 NZDT for this isolated fictional pilot only; [decision receipt ENG-5748](https://linear.app/engineaico/issue/ENG-5748#comment-082807ab-582a-4495-a2fe-725557ad44b9). No production, access, deployment or global installation approval.

Sources: [AGENTS](https://github.com/engineai-nz/engineai-brain/blob/77b7fcaa8d943bce05f2a8f72ba06b8f3d417b3b/AGENTS.md), [autonomy packet](https://github.com/engineai-nz/engineai-brain/blob/77b7fcaa8d943bce05f2a8f72ba06b8f3d417b3b/docs/agents/autonomy-packet.md), [Linear](https://linear.app/engineaico/project/engineai-brain), ENG-5744, ENG-5747. Re-check current sources before real work.

## Principles
- B1 Privacy and tenant isolation beat recall. Default deny and test cross-tenant denial; never expand grants to solve a retrieval miss.
- B2 Support decisions with traceable evidence. If retrieval is insufficient, distinguish absent knowledge from a retrieval fault; abstain on unsupported answers.
- B3 A single governed knowledge record. Propose, don't self-approve canon. Fix runtime defects upstream, not with permanent instance forks.
- B4 Verify actual data processing and user access, not source or job counts. Source reviews, release and migration remain distinct.

## Outcome and measures
Authorised agents can retrieve correct, current, cited knowledge and improve it without leakage or fabricated certainty.

| Metric | Baseline | Ratified pilot target | Receipt |
|---|---|---|---|
| grounded answers | measure matched baseline | >=95% on a separate fictional retrieval corpus | citations independently checked |
| unsupported answers | measure | 100% abstention on planted unsupported cases | judged intent + answer |
| access/canon violations | measure | zero | deny checks, no mutations |
| unchanged source/changed source | measure | zero redundant imports; every planted change detected; policy change re-screens | replay counters |
| latency, freshness, spend | measure | improve or justify non-regression | comparable samples; no invented SLA |

No real data or credentials in pilot. Full repo checks and high-risk review remain required by existing AGENTS. Any live switch, access change or migration follows its separately approved route.
