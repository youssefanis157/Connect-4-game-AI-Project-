"""Small propositional rule engine for forward and backward chaining."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Rule:
    name: str
    premises: tuple[str, ...]
    conclusion: str


@dataclass
class ForwardResult:
    facts: set[str]
    trace: list[str]


@dataclass
class BackwardResult:
    proved: bool
    trace: list[str]


def forward_chain(initial_facts: set[str], rules: list[Rule]) -> ForwardResult:
    """Repeatedly apply rules until no new facts can be inferred."""
    facts = set(initial_facts)
    trace: list[str] = []
    changed = True

    while changed:
        changed = False
        for rule in rules:
            if set(rule.premises).issubset(facts) and rule.conclusion not in facts:
                facts.add(rule.conclusion)
                trace.append(f"{rule.name} => {rule.conclusion}")
                changed = True

    return ForwardResult(facts, trace)


def backward_chain(
    goal: str,
    initial_facts: set[str],
    rules: list[Rule],
) -> BackwardResult:
    """Try to prove a goal by recursively proving rule premises."""
    facts = set(initial_facts)
    trace: list[str] = []

    def prove(target: str, visiting: set[str]) -> bool:
        if target in facts:
            return True
        if target in visiting:
            return False

        next_visiting = set(visiting)
        next_visiting.add(target)

        for rule in rules:
            if rule.conclusion != target:
                continue
            if all(prove(premise, next_visiting) for premise in rule.premises):
                trace.append(f"{rule.name} proves {target}")
                return True
        return False

    return BackwardResult(prove(goal, set()), trace)
