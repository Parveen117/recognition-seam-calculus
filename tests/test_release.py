from pathlib import Path

from rsc_examples.common import sha256_file
from scripts.generate_release import generate_release


def test_release_generation_is_deterministic(tmp_path: Path) -> None:
    first_dir = tmp_path / "first"
    second_dir = tmp_path / "second"

    first_manifest = generate_release(first_dir)
    second_manifest = generate_release(second_dir)

    assert first_manifest == second_manifest
    assert first_manifest["release"] == "v0.1.0"
    assert [item["path"] for item in first_manifest["files"]] == [
        "compatibility_witness.json",
        "generated_ledgers.json",
        "ordered_product_calibration.json",
        "phase_seam_holonomy.json",
        "target_blind_transport.json",
    ]

    for item in first_manifest["files"]:
        assert sha256_file(first_dir / item["path"]) == item["sha256"]
        assert (first_dir / item["path"]).read_bytes() == (second_dir / item["path"]).read_bytes()
