"""Generate deterministic JSON evidence and a SHA-256 manifest."""

from __future__ import annotations

import argparse
from pathlib import Path

from rsc_examples.common import sha256_file, write_canonical_json
from rsc_examples.release import run_all_examples


def generate_release(output_dir: Path) -> dict[str, object]:
    output_dir.mkdir(parents=True, exist_ok=True)
    results = run_all_examples()

    generated: list[Path] = []
    for name, payload in sorted(results.items()):
        path = output_dir / f"{name}.json"
        write_canonical_json(path, payload)
        generated.append(path)

    manifest = {
        "schema": "rsc.release_manifest.v1",
        "release": "v0.1.0-rc1",
        "files": [
            {
                "path": path.name,
                "sha256": sha256_file(path),
                "size_bytes": path.stat().st_size,
            }
            for path in generated
        ],
    }
    manifest_path = output_dir / "manifest.json"
    write_canonical_json(manifest_path, manifest)
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("release/v0.1.0-rc1"),
        help="Directory for deterministic release evidence",
    )
    args = parser.parse_args()
    manifest = generate_release(args.output)
    print(f"Generated {len(manifest['files'])} evidence files in {args.output}")


if __name__ == "__main__":
    main()
