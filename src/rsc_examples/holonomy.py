"""Exact nonlinear phase-seam holonomy calibration on T^2 x Z."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Callable


@dataclass(frozen=True)
class PhaseSeamState:
    """Two torus coordinates, measured in turns, plus integer seam memory."""

    theta1: Fraction
    theta2: Fraction
    memory: int

    def normalized(self) -> "PhaseSeamState":
        return PhaseSeamState(self.theta1 % 1, self.theta2 % 1, self.memory)


@dataclass(frozen=True)
class GroupElement:
    theta1: Fraction
    theta2: Fraction
    memory: int

    def normalized(self) -> "GroupElement":
        return GroupElement(self.theta1 % 1, self.theta2 % 1, self.memory)

    def is_zero(self) -> bool:
        value = self.normalized()
        return value.theta1 == 0 and value.theta2 == 0 and value.memory == 0


def chi(theta1: Fraction) -> int:
    """Declared seam crossing: 0 on the first half-circle, 1 on the second."""
    theta1 = theta1 % 1
    return 0 if theta1 < Fraction(1, 2) else 1


def a(state: PhaseSeamState) -> PhaseSeamState:
    return PhaseSeamState(state.theta1 + Fraction(1, 2), state.theta2, state.memory).normalized()


def a_inverse(state: PhaseSeamState) -> PhaseSeamState:
    return PhaseSeamState(state.theta1 - Fraction(1, 2), state.theta2, state.memory).normalized()


def b(state: PhaseSeamState, beta: Fraction) -> PhaseSeamState:
    return PhaseSeamState(state.theta1, state.theta2 + beta, state.memory + chi(state.theta1)).normalized()


def b_inverse(state: PhaseSeamState, beta: Fraction) -> PhaseSeamState:
    return PhaseSeamState(state.theta1, state.theta2 - beta, state.memory - chi(state.theta1)).normalized()


def state_difference(target: PhaseSeamState, source: PhaseSeamState) -> GroupElement:
    return GroupElement(
        target.theta1 - source.theta1,
        target.theta2 - source.theta2,
        target.memory - source.memory,
    ).normalized()


def seam_residue(
    transport: Callable[[PhaseSeamState], PhaseSeamState],
    source: PhaseSeamState,
    ledger: GroupElement,
) -> GroupElement:
    """Identity recognition and recognized transport specialization."""
    observed = state_difference(transport(source), source)
    return GroupElement(
        observed.theta1 - ledger.theta1,
        observed.theta2 - ledger.theta2,
        observed.memory - ledger.memory,
    ).normalized()


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def state_record(state: PhaseSeamState) -> dict[str, object]:
    return {
        "theta1_turns": fraction_text(state.theta1 % 1),
        "theta2_turns": fraction_text(state.theta2 % 1),
        "memory": state.memory,
    }


def run_holonomy_example(beta: Fraction = Fraction(1, 7)) -> dict[str, object]:
    """Run gamma=b^{-1}a^{-1}ba from u0 and certify local closure."""
    u0 = PhaseSeamState(Fraction(0), Fraction(0), 0)

    steps: list[tuple[str, PhaseSeamState, PhaseSeamState, GroupElement]] = []
    current = u0

    transitions: list[tuple[str, Callable[[PhaseSeamState], PhaseSeamState], Callable[[PhaseSeamState], GroupElement]]] = [
        ("a", a, lambda _s: GroupElement(Fraction(1, 2), Fraction(0), 0)),
        ("b", lambda s: b(s, beta), lambda s: GroupElement(Fraction(0), beta, chi(s.theta1))),
        ("a_inverse", a_inverse, lambda _s: GroupElement(Fraction(-1, 2), Fraction(0), 0)),
        ("b_inverse", lambda s: b_inverse(s, beta), lambda s: GroupElement(Fraction(0), -beta, -chi(s.theta1))),
    ]

    for name, transport, ledger_fn in transitions:
        ledger = ledger_fn(current)
        nxt = transport(current)
        residue = seam_residue(transport, current, ledger)
        if not residue.is_zero():
            raise AssertionError(f"Elementary transition {name} is not recognition-closed: {residue}")
        steps.append((name, current, nxt, ledger))
        current = nxt

    final_state = current
    endpoint_return_ledger = GroupElement(Fraction(0), Fraction(0), 0)
    holonomy = state_difference(final_state, u0)

    return {
        "schema": "rsc.phase_seam_holonomy.v1",
        "beta_turns": fraction_text(beta),
        "initial_state": state_record(u0),
        "steps": [
            {
                "arrow": name,
                "source": state_record(source),
                "target": state_record(target),
                "ledger": {
                    "theta1_turns": fraction_text(ledger.theta1),
                    "theta2_turns": fraction_text(ledger.theta2),
                    "memory": ledger.memory,
                },
                "local_residue": {"theta1_turns": "0", "theta2_turns": "0", "memory": 0},
            }
            for name, source, target, ledger in steps
        ],
        "final_state": state_record(final_state),
        "visible_phase_return": final_state.theta1 == u0.theta1 and final_state.theta2 == u0.theta2,
        "endpoint_return_ledger": {
            "theta1_turns": fraction_text(endpoint_return_ledger.theta1),
            "theta2_turns": fraction_text(endpoint_return_ledger.theta2),
            "memory": endpoint_return_ledger.memory,
        },
        "holonomy": {
            "theta1_turns": fraction_text(holonomy.theta1),
            "theta2_turns": fraction_text(holonomy.theta2),
            "memory": holonomy.memory,
        },
        "nonzero_holonomy": not holonomy.is_zero(),
    }
