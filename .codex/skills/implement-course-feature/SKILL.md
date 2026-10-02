---
name: implement-course-feature
description: Implement an APO laboratory/application feature while respecting course requirements, architecture boundaries, manual-algorithm rules, and repository checks.
---

Use this skill for normal feature requests in the APO repository.

1. Read `AGENTS.md`.
2. Identify the governing requirement file under `docs/requirements/`.
3. Read `docs/architecture/overview.md` and only the additional architecture docs needed for the task.
4. Classify the work into UI, application orchestration, domain model, algorithm, or infrastructure.
5. If the feature contains a course algorithm, also follow
   `.codex/skills/implement-manual-algorithm/SKILL.md`.
6. Keep the smallest coherent change. Do not refactor unrelated modules.
7. For a change spanning several modules or requiring design work, create an ExecPlan according
   to `.agent/PLANS.md`.
8. Add/update tests. Course algorithms require unit tests with small deterministic matrices.
9. Run the repository checks from `AGENTS.md`.
10. In the final summary, state:
    - what requirement was implemented;
    - which modules changed;
    - whether any library algorithm was used;
    - test/check status;
    - any unresolved course ambiguity.
