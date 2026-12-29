# Finish a task

**Make the next action obvious. Keep the reader oriented. Prove the way back.**

Use this for a new or changing interaction. For advice alone, answer from
the relevant catalog without producing a prototype or review record. In a review, report findings and
leave the artifact alone. For a wording change, use just the copy test. Skip
this workflow for an ordinary email, guide or presentation.

## 1. Choose a surface

Name the person, their task and the result in one sentence. Open the closest
working screen. Record what should stay familiar and the decision that still
needs design. When that decision is open, compare two layouts using the same
fictional examples. Keep a good existing layout when it already works.

| The reader needs to | Start here | Test the decision |
|---|---|---|
| Compare or act on several requests | A queue with aligned columns, filters and a short detail inspector | Choose three rows, filter out two, resize, then reopen the first. Can the reader predict the full affected set? |
| Share an existing item on a phone | A short sheet using familiar platform actions | Distinguish copying a link from sending or creating one. Keep audience, expiry and access management visible. Cancel sharing and deny clipboard access. |
| Explain a change in a metric | A chart, short conclusion and accessible data table | Change date and cohort, open a point and come back. Check denominator, units, period, sample size and suppression in the summary, chart, table and export. Keep null distinct from zero. |
| Edit several related fields or read a sequence | A dedicated page with clear progress and a return path | Reject an invalid value, recover the draft and return with query, sort, page and selection intact. |

On narrow screens, keep the task and its scope together. A selected detail
can replace a pane if Back restores the list. Use the host's existing white
workspace header where present, account controls, product names, brand type
and approved component family. Reuse the host's Fluent patterns where used.
Avoid a second header or a product-wide theme change.

## 2. Preserve behavior

Use [the Demo receipt](finish-review.json) as a model. Keep an independent
baseline before changing the surface. For a new flow, agree on expected
outcomes from the brief and mark them proposed until observed. Reviewers
keep their records private and use fictional examples.

1. Fix the task, route, actor and fixture. Assign a stable ID to each step.
   Record its control role and accessible name, exact permitted target IDs,
   request, result and material facts with stable keys. Include cancellation,
   denied access and recovery as separate steps. Record an empty target list
   for an action that changes nothing.
2. On the new revision, perform the same steps independently. Compare by ID,
   then compare every field. A removed action, swapped handler, different
   target or changed fact is a finding, even with the same button count.
   Inspect the actual request and resulting state. Mark unavailable evidence
   as a gap with a reason, owner and next action. Never fill gaps from the
   baseline. A screenshot alone cannot show what a button does.
3. For an intentional functional change, obtain the owner's decision and
   revise the baseline in a separate reviewed change. Retain both versions.
   Never waive a wrong target, omitted condition or accessibility failure
   through a style exception.

**Copy test.** Shorten “Select this button to copy the current link” to
“Copy link”. Retain “Anyone with the link can join”, the actual expiry and
who can revoke it, including device limits if applicable. Announce success
only after the copy succeeds. Preserve interpolation keys, object, scope,
units, inclusive bounds and reversibility. Test values below, at and above
a limit. Include long IDs, right-to-left names and translated punctuation.

## 3. Refine the rendered result

First correct harmful errors. Then compare the same state at the same width.

- Align titles, filters and columns. Group related work with space before
  adding panels. Keep density that helps comparison. Reserve space while
  loading to avoid moving controls under the pointer.
- Read the action, affected objects and consequence aloud. Remove duplicate
  introductions, generic headings and decorative badges. Keep status words,
  errors, progress and meaningful exceptions where the reader decides.
- Check typography, line breaks, data alignment, icons and color on real
  surfaces. Keep needed chart labels and a text alternative. Check equal
  endpoints, an isolated point, a long label and a final missing value.
- Separate current location, hover and keyboard focus. Try a persistent
  underline on the current link, then hover and focus its neighbor. Check
  compact navigation and forced colors. Borders, icons and gradients are
  judgment calls unless a measured defect shows otherwise.

A signed local presentation exception needs the affected rule, scope,
reason, owner, decision reference and review date. Confirm the sign-off
against the owner's source. Revisit it when the context changes or the date
arrives. It grants no release approval.

## 4. Test completion

Run the [nine web checks](web-app-playbook.md#finish-one-journey) at the
final revision. Record the route, fixture, actor, input method, width, state
and observation. Check enlarged text and custom spacing. Inspect first,
middle and settled frames, including reduced motion without an animation
event. Measure text and non-text indicators on actual composited backgrounds
in supported themes. Keep visual review and screen reader evidence separate.

In the Demo queue, select three, filter to one and check the confirmation
before submitting. Try copying an ID without opening its row. Recheck access
on submit, including a changed permission. Block duplicate saves, retain
the failed draft, announce recovery and reject a late reply for a different
item. Confirm the exact affected IDs. Returning restores the same view.

Use the [receipt schema](review-receipt.schema.json). Compare the two
journeys step by step. Report mismatches as failures and list untested steps
as incomplete. Say which checks actually passed. Include web_completion
only when the latest journey matches, all nine checks pass, no gaps remain
and evidence supports that same revision, task and route. Keep approval false.

## 5. Learn from the next flow

Compare the old and proposed guidance on the same brief. Vary the order
and hide the source from reviewers. Record first correct action, mistakes,
recovery, lost facts, time and false warnings. Include a visibly different
valid design and a case where evidence is unavailable.

For example, try a visible count of hidden selections. Seed a wrong count,
then try clearing hidden selections with a clear notice. Both correct designs
should work. Repeat on a second flow such as a batch export before proposing
a shared rule. Record the owner, source revision, observation, valid alternate,
decision and next review in the product's existing design record. Keep a
one-off fix local. Change shared guidance only through its owner and rerun
the cases after delivery. Never publish findings or store feedback implicitly.

## Choose the stress case that fits

- **Reports.** Use two fictional reports with the same column names. Switch
  accounts. A prior selection or private filter must not follow. In the original
  report, choose one of two identical labels, resort and refresh the same number
  of rows. Check the stable target, copy result and save request separately.
  Remove the last item on the last page and return to the closest valid result.
- **Missing results.** Distinguish first use, a filter with no matches,
  denied access, slow loading, a failed cell, a withheld value and zero.
  Show the appropriate action beside the problem. Do not reveal a hidden count.
- **Forms.** Try two errors and a late response. Keep the draft. Connect the
  summary to the fields and preserve the newest input. Prevent duplicate saves.
- **AI assistance.** Show scope, permitted sources, limits and real operation
  status. Report only observable phases and never private reasoning. Give a
  confidence number only when calibrated and explained. Let people review the
  exact effect before committing. Show rejection, partial success and recovery.
- **Visual review.** Compare the same content without decorative effects.
  Keep recurring metadata that helps comparison. A word count, badge count,
  layout preference or a hunch about authorship cannot establish a defect.
  For diagrams choose the smallest truthful form, preserve connector meanings
  and keep an editable source with the owner. Use accessible, self-contained exports.

For measured contrast, blocked access and keyboard regressions see
[the web checks](web-app-playbook.md#measure-the-difficult-states). A demonstrated
fault is a finding even when other evidence is missing. State the gaps too.
