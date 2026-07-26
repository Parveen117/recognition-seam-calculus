"""Generated-ledger admissibility checks and exact examples."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable, Literal

from sympy import Rational, log, pi, simplify

SourceKind = Literal["constitutive", "control", "reference", "topological"]
_ALLOWED_SOURCES = {"constitutive", "control", "reference", "topological"}


@dataclass(frozen=True)
class LedgerSpecification:
    name: str
    source_kind: SourceKind
    generator_id: str
    declared_at: int
    observation_at: int
    calibration_dataset_id: str
    evaluation_dataset_id: str
    additive: bool = True
    chart_covariant: bool = True

    def violations(self) -> tuple[str, ...]:
        problems: list[str] = []
        if not self.name.strip():
            problems.append("missing_name")
        if self.source_kind not in _ALLOWED_SOURCES:
            problems.append("unsupported_source_kind")
        if not self.generator_id.strip():
            problems.append("missing_generator")
        if self.declared_at >= self.observation_at:
            problems.append("not_declared_before_observation")
        if self.calibration_dataset_id == self.evaluation_dataset_id:
            problems.append("calibration_evaluation_leakage")
        if not self.additive:
            problems.append("missing_composition_law")
        if not self.chart_covariant:
            problems.append("missing_covariance_rule")
        return tuple(problems)

    @property
    def admissible(self) -> bool:
        return not self.violations()


def additive_path_ledger(edge_values: Iterable[Fraction]) -> Fraction:
    return sum(edge_values, start=Fraction(0))


def inverse_consistent(value: Fraction, inverse_value: Fraction) -> bool:
    return value + inverse_value == 0


def van_der_waals_rectangle_work(
    gas_constant: Rational,
    temperature_0: Rational,
    temperature_1: Rational,
    volume_0: Rational,
    volume_1: Rational,
    excluded_volume: Rational,
):
    """Exact constitutive loop integral R(T1-T0) log((V1-b)/(V0-b))."""
    if not (volume_0 > excluded_volume and volume_1 > excluded_volume):
        raise ValueError("The van der Waals domain requires V0,V1 > b")
    return simplify(
        gas_constant
        * (temperature_1 - temperature_0)
        * log((volume_1 - excluded_volume) / (volume_0 - excluded_volume))
    )


def run_generated_ledger_examples() -> dict[str, object]:
    admissible_spec = LedgerSpecification(
        name="reference-cycle-work",
        source_kind="constitutive",
        generator_id="vdw-work-one-form-v1",
        declared_at=10,
        observation_at=20,
        calibration_dataset_id="calibration-cycle-A",
        evaluation_dataset_id="held-out-cycle-B",
    )
    retrospective_spec = LedgerSpecification(
        name="post-hoc-cancellation",
        source_kind="reference",
        generator_id="observed-residual-itself",
        declared_at=20,
        observation_at=20,
        calibration_dataset_id="same-cycle",
        evaluation_dataset_id="same-cycle",
    )

    edge_values = [Fraction(3, 5), Fraction(-1, 10), Fraction(7, 10)]
    path_value = additive_path_ledger(edge_values)
    split_value = additive_path_ledger(edge_values[:2]) + additive_path_ledger(edge_values[2:])

    control_value = additive_path_ledger([Fraction(1, 4), Fraction(1, 3), Fraction(-1, 12)])
    topological_winding = 3
    topological_value = 2 * pi * topological_winding

    work = van_der_waals_rectangle_work(
        gas_constant=Rational(8, 1),
        temperature_0=Rational(2, 1),
        temperature_1=Rational(5, 1),
        volume_0=Rational(3, 1),
        volume_1=Rational(7, 1),
        excluded_volume=Rational(1, 1),
    )

    if path_value != split_value:
        raise AssertionError("Additive path composition failed")
    if not inverse_consistent(path_value, -path_value):
        raise AssertionError("Inverse consistency failed")
    if not admissible_spec.admissible:
        raise AssertionError("Valid generated ledger was rejected")
    if retrospective_spec.admissible:
        raise AssertionError("Retrospective cancellation was accepted")

    return {
        "schema": "rsc.generated_ledgers.v1",
        "admissible_specification": {
            "name": admissible_spec.name,
            "source_kind": admissible_spec.source_kind,
            "generator_id": admissible_spec.generator_id,
            "declared_before_observation": admissible_spec.declared_at < admissible_spec.observation_at,
            "calibration_separated_from_evaluation": admissible_spec.calibration_dataset_id != admissible_spec.evaluation_dataset_id,
            "admissible": admissible_spec.admissible,
            "violations": list(admissible_spec.violations()),
        },
        "retrospective_specification": {
            "admissible": retrospective_spec.admissible,
            "violations": list(retrospective_spec.violations()),
        },
        "composition": {
            "edge_values": [str(value) for value in edge_values],
            "whole_path": str(path_value),
            "split_composition": str(split_value),
            "additive": path_value == split_value,
            "inverse_consistent": inverse_consistent(path_value, -path_value),
        },
        "generated_examples": {
            "control_protocol_value": str(control_value),
            "topological_winding": topological_winding,
            "topological_ledger": str(topological_value),
            "van_der_waals_rectangle_work": str(work),
        },
        "retrospective_cancellation_rejected": True,
    }
