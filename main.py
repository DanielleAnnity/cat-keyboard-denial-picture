"""Write the bundled contest picture without runtime image dependencies."""

import hashlib
import os
from pathlib import Path


PICTURE_SHA256 = "ca6fb687b7d318a180eb4da7391023957bcd8e50f030a453a07dd06d02059404"


def main() -> None:
    picture = Path(__file__).resolve().with_name("cat-keyboard.jpg")
    data = picture.read_bytes()
    if hashlib.sha256(data).hexdigest() != PICTURE_SHA256:
        raise ValueError("Bundled picture failed its SHA-256 integrity check")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
