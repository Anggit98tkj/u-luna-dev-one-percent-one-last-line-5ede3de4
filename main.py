"""One Percent, One Last Line.

A dying phone spends its final percent on one urgent, funny truth,
written atomically to /output/entry.txt.
"""

import os
import tempfile

LINE = (
    "Screen dimming, soul at 1%, last words: "
    "the charger you're hunting with my flashlight is under your butt."
)


def main() -> None:
    assert 1 <= len(LINE.encode("utf-8")) <= 159
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(output_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
