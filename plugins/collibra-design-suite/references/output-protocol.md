# Output protocol

The suite uses a final-first interface so the user can copy the useful result
without reading a ceremony. The user can ask for the reasoning surface when it
helps them review or learn.

## Default refinement

Return only the final content. Do not add a preamble, a generic explanation,
or a change log unless requested.

## Before and after

When requested, return:

```text
Before
[original]

After
[refined version]

What changed
- [meaningful change]
- [meaningful change]

Checks
- Audience: [persona or assumption]
- Medium: [medium]
- Tone: [primary mode]
- Preserved: [facts, links, quotes, names, code, or other protected spans]
- Review boundary: [what still needs a person]
```

Keep the change list short and specific. Explain a move, not your effort.

## Review

Return a one-line verdict, then ranked findings. Include the inspected surface
and the evidence level when a claim depends on rendering or execution.

## Design brief

Return:

1. reader outcome;
2. recommended contract slice;
3. key states and accessibility expectations;
4. evidence, maturity, and open decisions; and
5. smallest next action.

## No-edit and embedded modes

`detect only` and `what would you change?` do not edit. `embedded` returns only
the result required by the calling workflow. If the user asks for a file edit,
read the entire current file first and make the smallest requested change.
Report the path, the sections reviewed, and any sections you could not cover.

## Audience and authoring content

Use `catalog/content/guide-patterns.json` for the ordered Design → bundled
Collibra refinement → audience-ready review. The process produces audience
content, not a published review log.

Keep presentation copy, native speaker notes, facilitator prompts, and private
editorial work distinct. Speaker notes and collaborator-visible board areas
can hold useful delivery prompts, but are not private. Keep alternatives,
unresolved drafting choices, assistant conversation, and tool diagnostics in
the private handoff. Retain evidence, meaningful uncertainty, required
disclosure, and genuine credit where the audience needs them.
