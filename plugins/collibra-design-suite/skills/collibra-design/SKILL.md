---
name: collibra-design
description: >-
  Explain a Collibra design pattern, compare options or make a web app, Artifact, dashboard,
  prototype, diagram, UI flow or data story. Apply reader-first contracts for
  audience, tone, accessibility, state and evidence boundary. In Collibra Workspace, Office files route
  to collibra-deck, collibra-doc and collibra-sheet. Not for a prose-only rewrite.
metadata:
  version: "1.13.0"
---

# Collibra design

When building or changing an interface, apply only the relevant stress cases in `../../references/finish-a-task.md` even if the brief does not name the system. Check the actual outcome before handoff.

Apply this skill by default when its task matches relevant Collibra work; the
user need not name it. Respect explicit user preferences and use only the
smallest relevant guidance. Before brand-dependent work, follow
`../../references/brand-refresh.md`, including its 60-day source review check.

Follow the requested outcome. Use relevant Collibra guidance even when the
reader asks a question without naming the design system.

- **Advice.** Read `../../references/contract-index.md` and the relevant
  catalog entry only. For example, “Should a request open beside the list?”
  maps to `ux.inspect.list-detail` in `../../references/catalog/ux/patterns.json`.
  Explain the tradeoff and how to retain selection when returning. Stop
  there. A question about a screen does not authorize building it.
- **Review.** Route critique and accessibility checks to `collibra-review`.
  Rank observed problems and leave the artifact unchanged.
- **Create or change.** Only when the user wants the artifact made or
  changed, read `../../references/contract-index.md` and the applicable part
  of `../../references/creation-playbook.md`. For an interactive surface,
  use `../../references/finish-a-task.md` to choose a layout and capture
  expected behavior before editing. For a web app also read
  `../../references/web-app-playbook.md`. Apply its finish pass before
  calling a flow complete. Report missing checks and leave the flow in
  review if evidence is incomplete.

For an SOP, employee/manager task guide or linked Quick Task, use the bundled
`collibra-sop` skill for the procedure workflow and apply the relevant design
guidance here.

For interactive Sheets trackers, use [editable dates and completion](../../references/creation-playbook.md#editable-tracker-dates-and-completion) and route implementation to `collibra-sheet`.

For audience-facing Docs, Sheets and Slides, read `reader_authoring` in
`../../references/catalog/content/guide-patterns.json`. Frame the reader's
question and next action, then choose the main view and supporting detail.
Use native features only when they help that task. Keep material conditions
beside claims or actions and preserve requested structure, order and visibility.
Add speaker notes only when requested. Preserve existing notes during edits.
Complete the six checks in
`../../references/catalog/content/authoring-review.schema.json` before a
content-ready claim. Record missing native or rendered inspection as
`not-checked` in the private handoff; a useful draft may still be delivered.

For creation, continue with the detailed guidance in `../../references/collibra-design-details.md`.
