# Web-app creation playbook

Use this reference when the requested result is an interactive web app or a
web-app prototype. The app remains a prototype unless its actual host,
services, security, data, and release evidence establish more.
Apply the bundled `medium.web-app` guidance as a local creation adaptation; it
does not claim a measured brand rule.

Before editing a working flow, use [Finish a task](finish-a-task.md) to
choose a route and freeze the expected behavior. Use its worked comparison
alongside the nine checks below. Keep incomplete reviews open.

## Model the experience before styling

Write down the primary reader and decision, then define:

1. **Journey:** the entry condition, useful action, result, and safe recovery.
2. **Screens:** each distinct place the reader needs, with its purpose, primary
   action, and way back. Prefer one screen when it can carry the task clearly.
3. **State model:** loading, empty, error, ready, and long-content behavior,
   plus disabled, partial, proposed, or confirmed states when they matter.
4. **Information contract:** stable facts and behavior separate from tone,
   density, layout, and other per-output style choices.

Use the portable `design-brief.schema.json` when the result crosses tools or
has several outputs. Keep fact IDs, state, and source intact in every output.

## Public portable prototype

Create one offline HTML file with embedded CSS and optional JavaScript. Use
semantic HTML, native controls, and portable system fonts. Use only the
existing approved token catalog for Collibra values; an operational fallback
must be labeled as such rather than added as a new brand value.

The file must have no remote resources, packages, network requests, analytics,
tracking, cookies, local or session storage, service worker, authentication,
or hidden persistence. It must not claim a backend, live data, deployment,
security review, production readiness, or a user identity it cannot verify.

Acceptance checks:

- landmarks, headings, labels, instructions, statuses, and tables have useful
  semantics and a logical reading order;
- every interaction works by keyboard, focus is visible, and focus order
  follows the reading order;
- text and shape carry state as well as color, and accessible names describe
  control actions;
- loading changes are announced without stealing focus; empty and error states
  explain the condition and smallest safe recovery; long content wraps or
  scrolls within a named region without hiding actions;
- content reflows at narrow widths without page-level horizontal scrolling,
  and controls remain usable at touch sizes;
- non-essential motion respects `prefers-reduced-motion`; and
- the useful reading path remains available when JavaScript is unavailable
  whenever the task permits it.

Inspect source and run meaningful automated checks. Describe rendered,
keyboard, assistive-technology, responsive, and browser checks as
`not-checked` until they are actually performed.

## Native or private route

Use a native or private creation tool only when it is available on the current
host, it materially improves the requested result, and the user has separately
authorized its effects. Pass the same portable brief without adding private
labels or paths to public output. Tool availability does not authorize login,
tenant access, file persistence, publication, deployment, or production
changes. If the route is unavailable, return the public portable prototype or
an implementation-ready brief instead of claiming the private result exists.

## Handoff

Return the runnable prototype and a compact state-and-evidence handoff. Use
`review-receipt.schema.json` when a machine-readable receipt helps. The receipt
separates generated, proposed, reviewed, and confirmed content and records
each check as `checked` or `not-checked`; it never grants approval.

## Finish one journey

**Make the next action obvious. Keep the reader oriented. Prove the way back.**

Take one task from entry through a result and a recoverable mistake. Use the
existing Collibra tokens, voice, navigation, account controls and terminology.
In a shared workspace, preserve the active context and filters when the reader
opens a detail or returns from another tool. Show which data and scope an
action affects before committing it. A new page rarely needs another masthead.

For example, in a Demo queue of fictional requests, open the oldest request,
change a date and trigger a validation failure. Preserve the edit. Explain how
to fix it beside the field. After saving, announce the outcome and return to
the same filtered list. If the item disappeared, move focus to the next
meaningful row or empty state.

Review the rendered result with [the editing checklist](ai-tells.md).
Remove any line that restates a heading, any badge that only repeats a normal
status and any panel that adds no grouping. Keep meaningful conditions and
labels. Compare the page with its neighbours. Check text alignment, wrapping,
reading order and what actually attracts attention. Fix defects and repeat
the affected steps on the final revision.

| Result key | What to demonstrate on this route |
|---|---|
| narrow | At 320 CSS pixels, reflow the page. Keep any essential two-dimensional table scroll local and named. |
| wide | At 1024 CSS pixels or wider, resize with a detail selected. Keep the selection and a usable path back. |
| keyboard | Complete the task both ways with visible, unobscured focus. Check Escape, dialog return and sticky bars. |
| assistive | Use a screen reader. Check names, errors, changes in status and meaningful order. Name the tool used. |
| contrast | Measure actual text and control pairs, including hover and selected states. Pair colour with words or shape. |
| motion | Try reduced motion and a solid alternative to translucent layers. Keep the outcome apparent. |
| states | Try waiting, no results, long labels, limited access and populated data. Avoid shifting the action under a pointer. |
| recovery | Cause a failure and retry. Preserve input and prevent duplicate saves. |
| visual | A person reviews both widths and verifies that the main action, scope and outcome remain clear. |

These widths are review samples, not brand breakpoints. Keep a partial review
when a check fails or is unavailable. State the failure and next action. Never
turn an automated scan into a human observation. For a completed review of one
flow, include `web_completion` in the [receipt](review-receipt.schema.json)
with revision, route, task, measured widths and all nine results. Each result
needs `"result": "pass"`, a `method` and a concrete `observation`. Include
supporting evidence in the checked entries. A schema can check completeness
of the record. A reviewer still has to verify the observations. Approval stays
false. Keep test evidence private and free of real people or customer data.

## Measure the difficult states

Test a narrow pane in a wide window. Enlarge text to 200% separately and
check custom text spacing. At 400% zoom, let sticky regions scroll away if
they obscure focus. Keep the skip link, account, first and last fields, and
close action reachable. When a trigger disappears, return focus to a neighbor.
Support keyboard and single-pointer alternatives to dragging. Prefer generous
touch areas. The 24 by 24 CSS pixel minimum has [exceptions](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
An icon can be smaller than its hit area.

Measure text on the actual background without rounding up. Use 4.5 to 1 for
normal text including small bold labels. The 3 to 1 large-text threshold
starts at 18pt regular or 14pt bold, equivalent to 24 or 18⅔ CSS pixels.
Check required non-text indicators against adjacent colors at 3 to 1.
Block the font and icon assets, try a long name, and repeat in forced colors.
Keep focus, current location and hover distinct. Use approved icon variants
without modifying official artwork. Preserve the reading order in each locale.

Keep measured evidence separate from approval. When recording a journey,
declare relevant checks in the baseline and record the actual samples in
the observed journey. For example, these two fields belong in separate records.

```json
{"required_measurements":{"blocked":"restricted","save":"text","edge":"control"}}
```

```json
{"measurements":{"blocked":{"kind":"restricted","revealed":false},"save":{"kind":"text","size_px":16,"bold":true,"ratio":4.8},"edge":{"kind":"control","ratio":3.1}}}
```

Record only whether a restricted name, count or value appeared. Never put
restricted content in the receipt. A missing planned measurement is incomplete.
An observed failure takes priority and keeps the remaining gaps visible.
