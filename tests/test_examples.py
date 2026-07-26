from fractions import Fraction

from rsc_examples.blind_transport import run_blind_transport_example
from rsc_examples.compatibility_witness import run_compatibility_witness
from rsc_examples.holonomy import run_holonomy_example
from rsc_examples.ledgers import run_generated_ledger_examples
from rsc_examples.ordered_product import run_ordered_product_calibration


def test_phase_seam_holonomy() -> None:
    result = run_holonomy_example(Fraction(1, 7))
    assert result["visible_phase_return"] is True
    assert result["holonomy"] == {"theta1_turns": "0", "theta2_turns": "0", "memory": 1}
    assert result["nonzero_holonomy"] is True
    assert all(step["local_residue"]["memory"] == 0 for step in result["steps"])


def test_target_blind_birth_loss() -> None:
    result = run_blind_transport_example()
    assert result["repair_ranks"] == {"x": 2, "y": 1, "z": 2}
    assert result["a"]["loss"] == 1 and result["a"]["birth"] == 0
    assert result["b"]["loss"] == 0 and result["b"]["birth"] == 1
    assert result["ba"]["repair_index"] == 0
    assert result["index_additive"] is True


def test_ordered_product_50_45_5() -> None:
    result = run_ordered_product_calibration()
    assert result["collapse_representation"] == "canonical_rank_normal_form"
    assert result["formal_dimension"] == 50
    assert result["collapsed_rank"] == 45
    assert result["blind_dimension"] == 5
    assert result["split_occurrence_determinant"] == -2592
    assert result["repaired_rank"] == 50
    assert result["full_recovery_certified_in_canonical_coordinates"] is True


def test_generated_ledgers() -> None:
    result = run_generated_ledger_examples()
    assert result["admissible_specification"]["admissible"] is True
    assert result["retrospective_specification"]["admissible"] is False
    assert "not_declared_before_observation" in result["retrospective_specification"]["violations"]
    assert "calibration_evaluation_leakage" in result["retrospective_specification"]["violations"]
    assert result["composition"]["additive"] is True
    assert result["composition"]["inverse_consistent"] is True
    assert result["generated_examples"]["van_der_waals_rectangle_work"] == "24*log(3)"


def test_compatibility_sign_reversal() -> None:
    result = run_compatibility_witness()
    assert result["projection_idempotent"] is True
    assert result["raw_pairing"] == "15/4"
    assert result["compatible_pairing"] == "-1/4"
    assert result["sign_reversed"] is True
