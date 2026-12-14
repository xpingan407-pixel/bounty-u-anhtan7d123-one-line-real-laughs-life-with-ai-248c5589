import os
import shutil
import subprocess
import tempfile
from pathlib import Path

source = Path(__file__).with_name("main.py")

with tempfile.TemporaryDirectory() as temp_dir:
    temp_path = Path(temp_dir)
    copied_main = temp_path / "main.py"
    main_text = source.read_text()
    copied_main.write_text(main_text.replace("/output", temp_dir))

    subprocess.run([os.environ.get("PYTHON", "python3"), str(copied_main)], cwd=temp_dir, check=True)

    entry = (temp_path / "entry.txt").read_text()
    assert 1 <= len(entry) <= 140, f"entry.txt length must be 1..140 characters (got {len(entry)})"
    assert not entry.isspace(), "entry.txt must not be whitespace-only"

print("OK")
