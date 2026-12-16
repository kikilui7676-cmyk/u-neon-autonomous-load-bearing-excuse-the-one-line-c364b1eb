import os
from pathlib import Path

CLAUSES = [
    "That 'temporary' if-flag was meant for one Friday deploy;",
    "it now routes the entire payroll run,",
    "so deleting it would make payday a surprise for 400 people.",
]

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    line = " ".join(CLAUSES)
    assert len(line) <= 200
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
