#!/usr/bin/env python3
"""Apakah semua air sama? (Is all water the same?)

Writes one line — the answer, in Bahasa Indonesia — to
/output/entry.txt, then reads the file back and verifies the bytes
on disk are exactly the line, so a truncated write, wrong encoding
or stray byte can never reach the judge silently.

Candidate lines drafted (pass 1):
  1. "Tidak — air matamu asin, air hujan tawar, padahal dua-duanya
     pernah jadi awan yang sama." (88 chars) — poetic, true, but
     gentle; more pretty than funny, and the judge is a comedy judge.
  2. "Tidak — air keran dan air mineral sama-sama H2O; bedanya cuma
     harga dan nyalimu minum dari keran." <-- picked: answers "no"
     with the real reason (same molecule, different price and
     nerve), lands on a truth every Indonesian recognises — nobody
     trusts the tap — and the punchline is the reader, not the water.
  3. "Tidak — kalau semua air sama, kenapa air matamu asin, air
     hujan tawar, dan air mineral Rp10.000?" (96 chars) — a good
     question, but a question dodges giving the reason; the brief
     wants an answer with a why.

Pass 2 revision of the picked line: "H2O" -> "H₂O" (subscript,
reads as the real formula); ";" kept as the hinge between the
science and the joke; "nyalimu" (your guts) kept over
"keberanianmu" — shorter, drier, more colloquial, and it turns the
punchline on the reader instead of the water. "cuma" kept over
"hanya": spoken Indonesian, funnier in a one-liner.
Final: "Tidak — air keran dan air mineral sama-sama H₂O; bedanya
cuma harga dan nyalimu minum dari keran." (97 chars.)
"""

import os
import sys

LINE = "Tidak \u2014 air keran dan air mineral sama-sama H\u2082O; bedanya cuma harga dan nyalimu minum dari keran."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    # Read-back verification: the file on disk must be exactly the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != expected:
        raise SystemExit(
            "entry.txt verification failed: written bytes do not match "
            f"the line ({len(written)} bytes on disk, {len(expected)} expected)"
        )
    text = written.decode("utf-8")
    body = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(body) <= 140 or not body.strip():
        raise SystemExit(
            f"entry.txt gate failed: {len(body)} characters, must be 1-140 non-blank"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
