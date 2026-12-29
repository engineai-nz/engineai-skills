---
name: empirical-research
description: Test unfamiliar requests, uncertain tradeoffs and hypotheses against project principles and measurable goals using reproducible observations; use proportionately before consequential decisions or when prior fixes have failed.
---

# Empirical research

Answer a real decision, not a generic research question. Prefer the smallest experiment that can change a choice.

1. State the question, alternatives including doing nothing, relevant principle ID frozen on main at task start and goal, and what would disprove the favored hypothesis. A retrospective replay uses a frozen experiment snapshot as a counterfactual, never claims the principle existed historically.
2. Inspect authoritative project evidence and current product behavior. Distinguish directly observed results, owner-reported claims, inference and missing evidence. For unstable external facts, use current primary sources.
3. Set up the smallest representative test with expected behavior, failure conditions, safe fixtures, exact revision and authorized tools. Use synthetic data when the task is a trial; never copy client data, secrets or protected holdout into source or prompts. Test the entry point the user uses when feasible.
4. Gather a fair comparison with equivalent conditions, record raw measurements and any environment limitation. Compare outcomes against goal thresholds before choosing. If the experiment cannot run, say so; neither a successful script invocation nor a green source test proves a live user outcome.
5. Choose the simplest evidence-supported implementation, continue under the existing review/merge/approval rules, and explain what would change the recommendation. If authority is absent or a material business decision remains, park that action and continue independent work.
6. Record decision, evidence, tradeoff and follow-up in the existing issue or project agreement. Do not create an additional mandatory gate or substitute self-judgment for required fresh review.

For model A/B tests, equalize model/version, inputs, tools, budget and state. Separate builder, blinded evaluator and protected holdout author; never leak answer keys. Report failures, missing cases and uncertainty. Promote only with independent evidence and applicable project authority.
