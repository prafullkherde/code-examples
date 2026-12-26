## Problem
A retail company needs to document who interacts with its new online ordering platform and clarify ownership boundaries for compliance.

## Context
Stakeholders include external customers, internal sales staff, and the engineering team that builds the platform. The platform must integrate with a payment gateway and an inventory service.

## Decision
Use the lightweight C4 context model implemented in Python to produce a clear, deterministic textual diagram that can be embedded in design documents.

## Implementation
```python
from src.example import Actor, System, Relationship, Context, describe_context

ctx = Context()
ctx.add_actor(Actor(name="Customer", owner="Business"))
ctx.add_actor(Actor(name="Sales Rep", owner="Business"))
ctx.add_system(System(name="Online Ordering", owner="Engineering", description="Customer‑facing web app"))
ctx.add_system(System(name="Payment Gateway", owner="Third‑Party"))
ctx.add_system(System(name="Inventory Service", owner="Engineering"))
ctx.add_relationship(Relationship(source="Customer", target="Online Ordering", verb="uses"))
ctx.add_relationship(Relationship(source="Sales Rep", target="Online Ordering", verb="uses"))
ctx.add_relationship(Relationship(source="Online Ordering", target="Payment Gateway", verb="calls"))
ctx.add_relationship(Relationship(source="Online Ordering", target="Inventory Service", verb="queries"))
print(describe_context(ctx))
```
The script prints a structured description of actors, systems, and relationships.

## Validation
The output was reviewed by business analysts and engineers. Unit tests (see `tests/test_example.py`) confirm that the rendering includes all components and respects alphabetical ordering.

## Trade-offs
- **Simplicity vs. richness**: The model is easy to maintain but lacks visual diagram generation.
- **Static vs. dynamic**: Relationships are hard‑coded; changes require code updates.
- **Scope**: Only one container level is modeled; deeper C4 layers would need extensions.

## Limitations
- No support for automated diagram export (e.g., PlantUML).
- No persistence; the model lives only in memory.
- Cannot express conditional or optional relationships.
