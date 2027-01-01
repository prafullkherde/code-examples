# Lesson path migration

The repository is moving from one large dated `examples/` collection to
explicit learning tracks. New lessons must use the canonical directories
below.

| Legacy or broad path | Canonical path | Status |
|---|---|---|
| `examples/` UI lessons | `ui-lessons/angular/`, `ui-lessons/react/`, or `ui-lessons/shared/` | Migrate when touched |
| `examples/` AI lessons | `ai-lessons/` | New lessons use the canonical track |
| `examples/` architecture lessons | `architecture-lessons/` | New lessons use the canonical track |
| `examples/` platform lessons | `platform-lessons/` | New lessons use the canonical track |
| `examples/` Java/Python roadmap lessons | `roadmap-lessons/` | New lessons use the canonical track |

Legacy paths remain readable during migration so existing links do not break.
Do not duplicate a lesson solely to move it. When a lesson is migrated, update
the root README link and preserve its `source.json` provenance.

## Status labels

Every new lesson should identify whether it is:

- `conceptual` - a small model of a framework or system behavior;
- `framework-specific` - runs the relevant framework package or runtime; or
- `capstone` - runs a real application or deployment-oriented workflow.

The label belongs in `source.json` as `kind` and should be stated in the
lesson README.
