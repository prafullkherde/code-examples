"""Simple marketing campaign idea generator.

This module provides a single function, :func:`create_campaign_idea`, which builds a
human‑readable sentence from a target audience and a list of goals. It demonstrates
basic argument validation and string formatting without any third‑party dependencies.
"""

from __future__ import annotations


def create_campaign_idea(target_audience: str, goals: str) -> str:
    """Return a concise campaign idea.

    Args:
        target_audience: Description of the audience the campaign is aimed at.
        goals: The marketing goals, expressed as a short phrase.

    Returns:
        A formatted sentence like ``"Campaign for <audience>: <goals>."``.

    Raises:
        ValueError: If either ``target_audience`` or ``goals`` is empty or only whitespace.
    """
    audience = target_audience.strip()
    goal_text = goals.strip()

    if not audience:
        raise ValueError("target_audience must not be empty")
    if not goal_text:
        raise ValueError("goals must not be empty")

    return f"Campaign for {audience}: {goal_text}."
