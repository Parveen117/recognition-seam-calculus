"""Finite target-blind birth and loss calibration."""

from __future__ import annotations

from sympy import Matrix


def kernel_dimension(matrix: Matrix) -> int:
    return matrix.cols - matrix.rank()


def cokernel_dimension(matrix: Matrix) -> int:
    return matrix.rows - matrix.rank()


def run_blind_transport_example() -> dict[str, object]:
    transport_a = Matrix([[2, 0, 0], [0, 1, 1], [0, 0, 1]])
    transport_b = Matrix([[3, 0, 0], [0, 1, 0], [0, 0, 0]])
    recognition = Matrix([[1, 0, 0]])

    if recognition * transport_a != 2 * recognition:
        raise AssertionError("Arrow a does not intertwine recognition exactly")
    if recognition * transport_b != 3 * recognition:
        raise AssertionError("Arrow b does not intertwine recognition exactly")

    induced_a = Matrix([[1, 1]])
    induced_b = Matrix([[1], [0]])
    induced_ba = induced_b * induced_a

    ranks = {"x": 2, "y": 1, "z": 2}
    loss_a = kernel_dimension(induced_a)
    birth_a = cokernel_dimension(induced_a)
    loss_b = kernel_dimension(induced_b)
    birth_b = cokernel_dimension(induced_b)
    loss_ba = kernel_dimension(induced_ba)
    birth_ba = cokernel_dimension(induced_ba)

    ledger_a = birth_a - loss_a
    ledger_b = birth_b - loss_b
    ledger_ba = birth_ba - loss_ba

    if ranks["y"] - ranks["x"] != ledger_a:
        raise AssertionError("Repair-rank ledger failed for a")
    if ranks["z"] - ranks["y"] != ledger_b:
        raise AssertionError("Repair-rank ledger failed for b")
    if ranks["z"] - ranks["x"] != ledger_ba:
        raise AssertionError("Repair-rank ledger failed for ba")
    if (loss_ba - birth_ba) != (loss_a - birth_a) + (loss_b - birth_b):
        raise AssertionError("Repair index is not additive")

    return {
        "schema": "rsc.target_blind_transport.v1",
        "repair_ranks": ranks,
        "induced_maps": {
            "a": [[1, 1]],
            "b": [[1], [0]],
            "ba": [[1, 1], [0, 0]],
        },
        "a": {
            "loss": loss_a,
            "birth": birth_a,
            "rank_increment": ranks["y"] - ranks["x"],
            "repair_index": loss_a - birth_a,
        },
        "b": {
            "loss": loss_b,
            "birth": birth_b,
            "rank_increment": ranks["z"] - ranks["y"],
            "repair_index": loss_b - birth_b,
        },
        "ba": {
            "loss": loss_ba,
            "birth": birth_ba,
            "rank_increment": ranks["z"] - ranks["x"],
            "repair_index": loss_ba - birth_ba,
        },
        "index_additive": True,
        "clock_used": False,
    }
