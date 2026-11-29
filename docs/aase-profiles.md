# Technology profiles

WCAG 2.2 AA is the web target; map EN 301 549 requirements to the actual product and applicable edition/jurisdiction, and document that mapping before any compliance statement. AAA improvements are selective, not blanket requirements.

| Profile | Automated evidence | Manual evidence |
|---|---|---|
| Web / Blazor | Rendered routes, axe, DOM semantics, keyboard smoke | Keyboard, screen reader, contrast, zoom/reflow, dynamic states |
| Android / Compose | Semantics assertions, instrumentation, text scaling | Physical TalkBack, focus, touch targets, task completion |
| CLI / .NET | Plain output, non-color cues, structured alternatives, help | Screen reader/terminal and error recovery |
| Slidev / media | Rendered slides, captions/transcripts presence, link checks | Caption accuracy, reading order, motion, alternatives |
| Docs | Heading hierarchy, descriptive links, alt text | Meaning, comprehension, reading order |
| API / infra | Accessible docs, errors and operational interfaces | Representative consumer workflow; do not invent UI findings |
| Cognitive / education | Predictable interactions and feedback tests | Comprehension, plain language, alternatives, pacing, user review |

Unknown or unsupported test coverage must be explicitly recorded. An axe pass on an initial route is not an application-wide audit.
