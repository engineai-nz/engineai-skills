# EngineAI decision skills — isolated pilot v0.3

Three portable Agent Skills for existing projects. These are an EngineAI adaptation of the three-skill approach described by Lauren Tan, not copies of unpublished upstream skills. This candidate has not been installed, merged, deployed or approved as a replacement for any rule.

## Use
Load `design-principles` once per project or when a meaningful architectural tradeoff arises; `project-goals` on defining or altering an outcome; `empirical-research` when evidence is missing, contradictory, or a decision is consequential. Routine reversible implementation proceeds under the project’s current rules without invoking all three. Project profiles are ratified for the fictional pilot, not newly granted authority. In a real checkout, link to existing PRODUCT, SECURITY, DECISIONS and Linear instead of duplicating their contents.

The mandatory [EngineAI charter](https://github.com/engineai-nz/joes-engineering-playbook/blob/891d3528dd183778399d6395fe43021833f20e80/CHARTER.md) and effective repo AGENTS.md, protected scope and later authenticated decisions remain controlling. No new trigger, runner, permission, merge/release gate or user approval step. No change to the existing Playbook's tracked-file budget. Do not alter or install upstream Pstack skills in place.

The three directories under skills/ are portable SKILL.md files. Repository-local `.agents/skills/` and `.claude/skills/` contain byte-identical discovery copies for fresh Codex and Claude Project sessions. Update all three paths together; the alias check rejects drift. These paths are not evidence of native invocation, which must still be tested in a fresh session. They do not install skills globally or in the product repositories. The evaluation engine is offline and has no model credentials, network calls, or repository mutations. It consumes an independently authored answer-key JSON and blinded graded paired outcomes. It does not grade prose, run a model or certify an autonomous release.

Run the local checks:
```sh
python3 -m unittest discover -s tests -v
python3 eval/score.py --help
python3 eval/freeze.py --help
```
Each assessed decision carries a principle ID from the independently recorded task-start main snapshot. The freeze checker validates exact content and ancestry; it does not authenticate a self-asserted timestamp. Historical replay is counterfactual and distinct from prospective provenance. See eval/PROTOCOL.md for the evaluation handoff and promotion conditions. Package version 0.3.0 is a candidate; the real holdout stays with an evaluator who wrote none of these skill files.
