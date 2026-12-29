---
name: collibra-review
description: >-
  Review a Collibra-facing screen, flow, page, email, prompt, document, slide,
  diagram, chart, or content block before it ships. Use for design review,
  accessibility audit, content review, sanity check, or pre-send requests;
  return ranked, evidence-backed findings and do not silently redesign the
  artifact.
metadata:
  version: "1.13.0"
---

# Collibra pre-ship review

For interactive reviews, retain demonstrated failures even if other observations are missing. Identify gaps separately. Keep presentation preferences advisory and check evidence before reporting confidence.

Apply this skill by default when its task matches relevant Collibra work; the
user need not name it. Respect explicit user preferences and use only the
smallest relevant guidance. Before brand-dependent work, follow
`../../references/brand-refresh.md`, including its 60-day source review check.

For an interactive flow or chart, use `../../references/finish-a-task.md`.
Compare the actual targets, facts and outcomes with the earlier revision.
Report failed, missing and unobserved steps separately. Keep review read-only.


Use this as a review gate, not as an invisible rewrite: do not edit the artifact
in review mode.

Stop on exposed data. If a screenshot, sample record, log, export or fixture
carries real customer, employee or credential data, stop the review. Tell the
requester what kind of data appears and where, without repeating it, and resume
only after it is removed or replaced with synthetic data. Read
`../../references/contract-index.md`, the relevant bundled catalog, and
`../../references/output-protocol.md` before reporting findings.
For a web app, also read `../../references/web-app-playbook.md`. Apply its finish pass before calling a flow complete. Report missing checks and leave the flow in review if evidence is incomplete. When a
machine-readable handoff is requested, use
`../../references/review-receipt.schema.json`.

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


Continue with the detailed guidance in `../../references/collibra-review-details.md`.

## Register and medium

State the audience, purpose and register; estimate variance and density from
1 to 10, plus motion for interactive work. These are judgment aids, not
measurements or requirements. Ask one question only if a material read is
unclear. Apply `../../references/ai-tells.md` to the applicable medium.

- UI: hierarchy, actions, states, keyboard access and recovery.
- Document: takeaway, scan path, conditions, links and exported readability.
- Deck: story, decision, slide hierarchy, visual meaning and rendered delivery.
- Chart: comparison, units, axes, labels, source, scope and date.

Never invent a brand rule, measurement or research finding. Cite a supplied or
recognized source for requirements; label unsupported preferences as judgment.
Report only measurements and rendering you actually computed or observed.
