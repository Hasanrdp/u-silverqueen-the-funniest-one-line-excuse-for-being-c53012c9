import hashlib
import os

LINE = (
    "Sorry I'm late — I was ready early, so my toddler used the spare "
    "time to pour apple juice down my only clean shirt."
)
EXPECTED_BYTES = 117
EXPECTED_SHA256 = "f760a9bda8ab3f9bb056c31f9756b6e2d9a997b25aa190c50eee61c714b97da4"


def main():
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
