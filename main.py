"""Group words by anagram equivalence.

Two words group together when their casefolded forms hold the same
characters. Casefolding is what makes the public unicode example work:
the ligature in "file" folds to "fi", sharp-s folds to "ss", the Kelvin
sign folds to "k", and a final sigma folds to sigma, while a precomposed
accented letter stays distinct from its decomposed spelling. Groups keep
first-appearance order; words inside a group keep input order and their
original spelling.
"""

import os


def main() -> None:
    os.umask(0o022)
    name = os.listdir("/input")[0]
    with open(f"/input/{name}", encoding="utf-8") as f:
        words = f.read().split()
    groups: dict[str, list[str]] = {}
    for w in words:
        key = "".join(sorted(w.casefold()))
        groups.setdefault(key, []).append(w)
    os.makedirs("/output", exist_ok=True)
    out = f"/output/{name[:-3] if name.endswith('.in') else name}.out"
    with open(out, "w", encoding="utf-8") as f:
        f.write("".join(" ".join(g) + "\n" for g in groups.values()))
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
