# Detailed guidance

## Review in three passes

1. **Read as the person.** Can the intended reader understand the purpose,
   decision, action, state, and consequence without internal context?
2. **Check the contract.** Look for hierarchy, content, interaction states,
   accessibility, visual roles, evidence, terminology, and human-review
   boundaries that apply to the surface.
3. **Return fixable findings.** Rank only findings supported by what was
   inspected. Distinguish observed facts from inferences and name the smallest
   useful fix.

For audience-facing artifacts, check the `authoring_sequence` and `visibility`
contracts in `./catalog/content/guide-patterns.json`. Verify
the design and bundled `collibra-refine` passes from available evidence, then inspect
the audience view for meaning, completeness, readable structure, working links,
and note placement. Do not infer a completed refinement pass from an enabled
skill or a matching voice catalog. Report missing review evidence in the
private handoff; keep editorial questions and assistant narration out of the
artifact. Native speaker notes and separate facilitator prompts are not
private storage.

For slides, count final visible type roles and inspect likely misuse against
`./catalog/slides/type-role-usage.json`. Treat explanatory copy
in caption or eyebrow roles, role downshifts used to make content fit, and
native autofit as high-priority findings. Recommend reflow, fewer simultaneous
items, or complementary slides according to the contract; do not suggest a
smaller role as the repair.

For a deck, also use `./presentation-playbook.md`. Read the title
sequence and requested decision, check the purpose-specific narrative beats,
source coverage and fact states, then inspect composition and rendered
delivery. Distinguish a source storyboard or planned audition from inspected
slide renders. A complete beat list does not establish that the argument works.

For Google Docs, check `medium.google-doc` and
`visual.document-composition`. Confirm that the opening answers the reader's
question, headings form a useful scan path, panels and visuals have a content
role, tabs represent distinct durable tasks, and exported pages preserve
readability, links, alt text, contrast, and page breaks.
For native visual recipes, also apply `native_visuals` in the guide-pattern
catalog: inspect all visible text against the minimum font floor, preserve
material conditions beside actions, and distinguish editable native structures
from image or UI-only substitutes. Proposed recipes need actual rendered
review in the consuming surface before any acceptance claim.

For visual claims, say whether you inspected a rendered surface, screenshot,
live page, or only source code. Do not claim contrast, focus, responsive
behavior, reading order, or overflow was verified without observing the actual
surface or a meaningful test artifact.

## Finding format

Return a short verdict followed by findings in this shape:

`[severity] Location: problem. Why it matters. Smallest safe fix. Contract
or evidence.`

Use `blocker`, `high`, `medium`, or `low`. Prefer a few high-value findings to
an exhaustive style list. Call out existing strengths when they materially
change the decision, but do not bury the fixes.

In a review receipt, keep generated, proposed, reviewed, and confirmed items
separate. Mark each evidence check `checked` or `not-checked`, name the method
or reason, and record only what that evidence supports. A receipt is not an
approval, release decision, or proof of checks that were not run.

Do not edit the artifact in review mode. If the user explicitly asks for
`fix`, apply only the accepted blocking fixes after presenting the review and
then report what changed. If the artifact is not available, say what cannot be
reviewed and give the narrowest next request needed to continue.

## Preserve mission and visual meaning

For new decks or substantial composition redesigns, follow the mission and
`visual_reasoning` workflow in `./presentation-playbook.md` and
`./catalog/visual/composition-intents.json`. Preserve WHY,
WHAT and ASK; label a pilot as an example. Select from the available library
by semantic relationship and content fit before choosing a shell. Compare
same-content composition auditions and inspect representative renders before
a visual-selection claim. Review what the encoding explains, including task
states, hosting, trust crossings or release conditions where relevant. A
catalog name, clean geometry or shorter prose cannot establish visual meaning.
