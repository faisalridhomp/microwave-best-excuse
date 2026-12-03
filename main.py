"""microwave-best-excuse round-3 rebuild (Python 3.13, standard library only).

Writes one fixed line, a microwave's excuse for food that comes out
cold while the plate kept turning, to /output/entry.txt. Deterministic:
every run writes the same bytes. No network, no input, no randomness.

The line: the microwave did its whole routine -- it beeped and it spun --
and the heat simply stayed home. The blame lands on the absent heat,
not on the microwave, which is the excuse the brief asks for first.
Two clauses, reversal in the second, concrete appliance actions
(beeped, spun), 40 bytes: shorter than round 2's 67 and built for
first-read snap against a field whose median real line is 27 chars.

The line is written with no trailing newline: the gate counts a line
end like any other character, and the judge reads exactly the bytes
in the file.
"""

import os
import stat

LINE = "I beeped and spun; the heat stayed home."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert written == LINE.encode("utf-8"), "entry.txt bytes differ from LINE"
    assert mode == 0o644, "entry.txt mode is %o, expected 644" % mode
    # ASCII by design: the byte tie-break counts bytes, so a non-ASCII
    # character would silently change the entry's size class.
    assert all(ord(c) < 128 for c in LINE), "LINE must stay pure ASCII"
    assert 1 <= len(written) <= 280, "entry.txt must be 1-280 characters"
    assert b"\n" not in written, "entry.txt must be a single line"
    assert not written.endswith(b"\n"), "entry.txt must have no trailing newline"
    # Re-read after chmod: the mode change is the last mutation applied
    # to the file, so verify the bytes survived it unchanged before
    # reporting success, and cross-check the size independently of the
    # read buffer (a short read would otherwise pass the bytes check).
    with open(path, "rb") as f:
        after_chmod = f.read()
    assert after_chmod == written, "entry.txt changed after chmod"
    assert os.path.getsize(path) == len(LINE.encode("utf-8")), (
        "entry.txt size %d, expected %d"
        % (os.path.getsize(path), len(LINE.encode("utf-8")))
    )
    print(f"wrote {path} ({len(written)} bytes)")


if __name__ == "__main__":
    main()
