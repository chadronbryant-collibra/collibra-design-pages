# Detailed guidance

## Frame the result

Identify the reader, decision, medium, content or data source, and requested
output. Ask at most two focused questions only when missing inputs would
materially change the result. Otherwise make a low-risk assumption and label
it in the handoff. When the work will produce several outputs or move between
tools, use `./design-brief.schema.json` as the portable brief.
Return it to the user or pass it directly to the requested tool; do not persist
it automatically.

Choose a structure before decoration. Lead with the outcome, make hierarchy
and state visible, preserve supplied facts, and never invent evidence,
metrics, owners, dates, links, or brand approvals. Mark proposed data clearly.

## Route the request

1. Name the surface: product UI, UX flow, public web, email, chat, prompt,
   long-form guide, slide deck, document, diagram, chart, or AI-assisted
   experience.
2. Name the reader and their job. Use a working persona only as a reader lens,
   never as a stereotype. If the audience changes the meaning and the user did
   not provide it, ask one focused question; otherwise make a low-risk
   assumption and label it.
3. Choose one primary tone mode. Keep the three voice pillars steady while the
   emphasis changes for the moment and medium.
4. Select the smallest useful contract slice:
   - content or prose: `content/voice.json`;
   - a team hub, initiative page, or task guide: `content/guide-patterns.json`
     for native sections, conditional detail, and content visibility;
   - product controls or AI surfaces: `ui/components.json` plus
     `ux/patterns.json` and the relevant content rule;
   - visual composition, charts, or imagery: `visual/visual.json`;
   - branded documents: `content/voice.json` plus
     `visual.document-composition` in `visual/visual.json`; use native tabs only
     for distinct reader tasks and keep exact geometry with the document
     consumer;
   - diagrams and workflows: `visual/visual.json` plus
     `visual/diagram-theme-suite.json`;
   - slide outputs: `slides-contract.md` plus the visual and content guidance
     and `visual/slide-grammar-suite.json` for reader-first visual variety;
   - foundations: `tokens/collibra.tokens.json` and semantic roles, not copied
     raw values.
5. Check maturity. `defined` is ready within its stated boundary; `proposed`,
   `open`, and `deferred` are not approved defaults. Keep the status visible.
6. Check the actual experience: keyboard access, focus, contrast, readable
   content, non-color cues, reduced motion, content expansion, states,
   recovery, provenance, and human review before a durable change.

Before drafting or generating any slide output, read and apply
`./slides-contract.md`. Preserve each text role's semantic job.
Caption and eyebrow roles are metadata, not overflow repair. If substantive
copy does not fit its role, follow the contract's author-time geometry and
escalation rules; do not downshift the role or rely on native autofit. Use
`./catalog/slides/type-role-usage.json` as the machine-readable
type contract. Before emitting native slide objects, also read and emit a
strict resolution against `./catalog/slides/layout-geometry.json`
when the slide has a semantic role stack, two or more aligned or distributed
components, a nonrectangular semantic surface, an outside label or leader, an
obstacle, or intentional decorative/mask/marker layering. Skip a new geometry
resolution only for a copy-only edit that leaves existing object geometry
unchanged.

## Build by medium

In Collibra Workspace, Office files route to `collibra-deck`, `collibra-doc` and `collibra-sheet`.
For a presentation, first read `./presentation-playbook.md`
and choose the appropriate purpose in
`./catalog/slides/presentation-story.json`. Build a source-bound
storyboard before drawing. Keep narrative, composition, and rendered critique
as separate passes. Use existing visual grammars and the intent workflow below; keep representative
rendered auditions distinct from source-only alternatives.

- In Claude Chat, return a self-contained Artifact. For a web Artifact, use one
  portable HTML file with embedded CSS and JavaScript, no external packages,
  remote assets, analytics, hidden tracking, network requests, or storage.
- For a public, portable web-app prototype, use the offline single-file path in
  `./web-app-playbook.md` and `medium.web-app`. Define the
  journey, screens, state model, semantic structure, keyboard path, and
  responsive behavior before styling. Include useful loading, empty, error,
  ready, and long-content states when the app can encounter them.
- Use native or private creation tools only when that host exposes them and the
  user has separately authorized their effects. A prototype does not establish
  authentication, backend behavior, persistence, deployment, or production
  readiness.
- In Cowork, write portable files only when the user requests a file and only
  into the user-connected folder in scope.
- For branded documents, apply `medium.google-doc` and
  `visual.document-composition`: open with the useful answer, create a visible
  scan path, and use panels, comparisons, sequences, figures, or native tabs
  only when the content has that relationship. Keep the result editable and
  verify the native document and exported pages.
- For decks, diagrams, UI flows, and data stories, return an editable structure
  with content, hierarchy, accessibility treatment, and explicit placeholders
  for unconfirmed facts.
- For spoken output, apply `medium.speech`, make the intended pace and estimated
  duration explicit, and preserve fact state and source in the working handoff.

Use semantic HTML and logical reading order. Provide keyboard operation,
visible focus, non-color cues, adequate contrast, reduced-motion behavior,
responsive reflow, safe overflow, useful empty states, and accessible names
where the medium supports them.

## Adjust and finish

After the first result, offer the relevant adjustment lanes in one compact
line: audience, hierarchy, density, tone, visualization, layout, evidence,
accessibility, or responsive behavior. Apply requested adjustments directly;
do not restart discovery unless the goal changed.

## Finish audience-facing content

Apply Design, then the bundled Collibra refinement contract, then the required
audience-ready `collibra-review` pass. Read the
`authoring_sequence` and `visibility` contracts in
`./catalog/content/guide-patterns.json`. Apply
`collibra-refine` in embedded mode. An internal refinement skill may add a
separate review when available, but public completion never depends on it.

For a visually structured native guide, read `native_visuals` in that catalog.
Choose a recipe from the reader's question, preserve its conditions, and keep
the proposed recipe maturity separate from live native capability and actual
rendered review. The consumer owns geometry and connector execution.

Keep the artifact ready for its audience. Put drafting choices and review
findings in the private handoff, not in published copy or off-canvas content.
Use native speaker notes or facilitator prompts only when requested, remembering
that collaborators may see them. Preserve existing notes during edits.

## Make the contract usable

Lead with the reader outcome or decision before the implementation detail. Put
technical identifiers, raw token names, and source references behind a useful
label such as `Implementation reference` or `Sources used`. Do not erase a
technical constraint; translate it, explain why it matters, and keep the exact
contract available for the builder.

When proposing an implementation, return:

1. the recommended reader-facing direction;
2. the contracts used and their maturity;
3. the key states, accessibility expectations, and review boundary; and
4. the smallest next action or open decision.

Distinguish what was generated, proposed, reviewed, and confirmed. Do not claim
visual or runtime validation unless the rendered result or meaningful test
evidence was inspected. When a machine-readable handoff helps, use
`./review-receipt.schema.json`; the receipt records evidence and states, not
approval.

Do not silently edit an artifact unless the user asked for an edit. If another
skill calls this one, return a compact brief that the calling skill can apply.

## Evidence and honesty

Separate what was observed from what was inferred. Never invent a source,
brand rule, accessibility result, product behavior, owner, date, or completion
state. A visual review requires a rendered surface, screenshot, or inspectable
artifact; otherwise say what could not be assessed.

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

## Org charts

To build a current, planned or mixed org chart, use the separate `orgchart`
plugin (`/orgchart`). This suite no longer bundles an org chart skill. Use
`./org-charts.md` for the layout families and design rules.
