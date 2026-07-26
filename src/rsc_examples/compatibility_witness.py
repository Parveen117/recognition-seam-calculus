"""Self-contained exact sign-reversal witness for compatibility projection."""

from __future__ import annotations

from sympy import Matrix, Rational


def run_compatibility_witness() -> dict[str, object]:
    projection = Matrix([[Rational(3, 19), Rational(-16, 19)], [Rational(-3, 19), Rational(16, 19)]])
    probe = Matrix([[1, 0]])
    raw_state = Matrix([Rational(15, 4), 1])

    raw_pairing = (probe * raw_state)[0]
    compatible_state = projection * raw_state
    compatible_pairing = (probe * compatible_state)[0]

    if projection * projection != projection:
        raise AssertionError("Compatibility map is not a projection")
    if raw_pairing != Rational(15, 4):
        raise AssertionError("Unexpected raw pairing")
    if compatible_pairing != Rational(-1, 4):
        raise AssertionError("Unexpected compatible pairing")

    return {
        "schema": "rsc.compatibility_sign_reversal.v1",
        "claim_boundary": (
            "Self-contained finite algebraic witness of the sign-reversal phenomenon; "
            "it does not publish or certify private continuum calculations."
        ),
        "projection_matrix": [[str(value) for value in row] for row in projection.tolist()],
        "projection_idempotent": bool(projection * projection == projection),
        "raw_state": [str(value) for value in raw_state],
        "compatible_state": [str(value) for value in compatible_state],
        "raw_pairing": str(raw_pairing),
        "compatible_pairing": str(compatible_pairing),
        "sign_reversed": bool(raw_pairing > 0 and compatible_pairing < 0),
    }
