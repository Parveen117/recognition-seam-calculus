"""Aggregate all deterministic paper-facing examples."""

from __future__ import annotations

from .blind_transport import run_blind_transport_example
from .compatibility_witness import run_compatibility_witness
from .holonomy import run_holonomy_example
from .ledgers import run_generated_ledger_examples
from .ordered_product import run_ordered_product_calibration


def run_all_examples() -> dict[str, object]:
    return {
        "phase_seam_holonomy": run_holonomy_example(),
        "target_blind_transport": run_blind_transport_example(),
        "ordered_product_calibration": run_ordered_product_calibration(),
        "generated_ledgers": run_generated_ledger_examples(),
        "compatibility_witness": run_compatibility_witness(),
    }
