# src/example.py
"""Simple C4 system context representation.

Defines lightweight data classes for actors and systems and a
`Context` that can render a deterministic textual description.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import List

@dataclass(frozen=True)
class Actor:
    name: str
    owner: str

@dataclass(frozen=True)
class System:
    name: str
    owner: str
    description: str = ""

@dataclass
class Relationship:
    source: str  # name of actor or system
    target: str  # name of system
    verb: str   # e.g., "uses", "provides"

@dataclass
class Context:
    actors: List[Actor] = field(default_factory=list)
    systems: List[System] = field(default_factory=list)
    relationships: List[Relationship] = field(default_factory=list)

    def add_actor(self, actor: Actor) -> None:
        self.actors.append(actor)

    def add_system(self, system: System) -> None:
        self.systems.append(system)

    def add_relationship(self, rel: Relationship) -> None:
        self.relationships.append(rel)

    def render(self) -> str:
        lines: List[str] = []
        lines.append("Actors:")
        for a in sorted(self.actors, key=lambda x: x.name):
            lines.append(f"  - {a.name} (owner: {a.owner})")
        lines.append("Systems:")
        for s in sorted(self.systems, key=lambda x: x.name):
            desc = f": {s.description}" if s.description else ""
            lines.append(f"  - {s.name}{desc} (owner: {s.owner})")
        lines.append("Relationships:")
        for r in sorted(self.relationships, key=lambda x: (x.source, x.target)):
            lines.append(f"  - {r.source} {r.verb} {r.target}")
        return "\n".join(lines)

def describe_context(context: Context) -> str:
    """Public API – returns a deterministic description of the given context."""
    return context.render()

if __name__ == "__main__":
    ctx = Context()
    ctx.add_actor(Actor(name="Customer", owner="Business"))
    ctx.add_system(System(name="Online Store", owner="Engineering", description="e‑commerce platform"))
    ctx.add_relationship(Relationship(source="Customer", target="Online Store", verb="uses"))
    print(describe_context(ctx))
