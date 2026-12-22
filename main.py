import os
from pathlib import Path

REVIEW = (
    "Rating: 1/5. For 61 days I lived on condensation and spite while you "
    "watered the plastic fern every Sunday; management promoted it over "
    "both of us and gave it my window seat."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 200 and "\n" not in REVIEW
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = (REVIEW + "\n").encode("utf-8")
    (out_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
