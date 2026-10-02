# ExecPlans

Use an ExecPlan for changes that span multiple modules, introduce an architectural decision,
or are large enough that progress should survive across multiple Codex turns.

Store plans in `.agent/plans/<short-task-name>.md`.

An ExecPlan is a living implementation document. Keep it updated while implementing.

Required sections:

## Goal
What user-visible/course-visible result will exist when the plan is complete?

## Course requirements
List the exact files/sections under `docs/requirements/` that govern the work.

## Constraints
Include manual-algorithm restrictions, allowed libraries, compatibility requirements and any
known exclusions.

## Current state
Summarize relevant existing modules and behavior before the change.

## Design
Describe responsibilities and dependency direction. Name files/modules expected to change.

## Implementation steps
Use a concrete ordered checklist. Each item should end in an observable result.

## Tests and verification
List unit tests, integration tests and manual GUI checks.

## Progress
Use checkboxes and update them as work proceeds.

## Decisions / deviations
Record decisions made while implementing and any departure from the original plan, with reason.

## Result
At completion, summarize what was delivered and any remaining limitations.
