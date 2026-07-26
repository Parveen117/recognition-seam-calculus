"""Exact degree-five 50/45/5 ordered-product calibration."""

from __future__ import annotations

from sympy import Matrix, eye, zeros


def collapse_matrix() -> Matrix:
    return eye(45).row_join(zeros(45, 5))


def split_occurrence_matrix() -> Matrix:
    return Matrix(
        [
            [-6, -6, 0, 0, 0],
            [0, 6, 0, 0, 0],
            [0, 0, -12, -6, 0],
            [0, 0, 6, 0, 0],
            [0, 0, 0, 0, 2],
        ]
    )


def full_repair_bank() -> Matrix:
    return zeros(5, 45).row_join(split_occurrence_matrix())


def run_ordered_product_calibration() -> dict[str, object]:
    collapse = collapse_matrix()
    split = split_occurrence_matrix()
    repair = full_repair_bank()
    repaired = collapse.col_join(repair)

    collapse_rank = collapse.rank()
    blind_dimension = collapse.cols - collapse_rank
    determinant = int(split.det())
    repaired_rank = repaired.rank()

    if collapse.shape != (45, 50):
        raise AssertionError("Collapse matrix has the wrong shape")
    if collapse_rank != 45 or blind_dimension != 5:
        raise AssertionError("The 50/45/5 calibration failed")
    if determinant != -2592:
        raise AssertionError("Unexpected split-occurrence determinant")
    if repaired_rank != 50:
        raise AssertionError("The repaired observation is not injective")

    return {
        "schema": "rsc.ordered_product_50_45_5.v1",
        "formal_dimension": 50,
        "collapsed_rank": collapse_rank,
        "blind_dimension": blind_dimension,
        "split_occurrence_matrix": [list(map(int, row)) for row in split.tolist()],
        "split_occurrence_determinant": determinant,
        "split_bank_injective_on_blind_kernel": determinant != 0,
        "minimum_full_repair_channels": blind_dimension,
        "repaired_rank": repaired_rank,
        "full_recovery_certified": repaired_rank == 50,
    }
