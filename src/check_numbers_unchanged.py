r"""Compare the numbers in two versions of paper/main.tex (used for wording-only passes).

Usage: python -m src.check_numbers_unchanged old.tex new.tex
Numbers are taken from the document body after removing comments, \label, \ref, \cite, \includegraphics
arguments and bibliography commands. Reports numbers that disappeared, numbers that are new, and
numbers whose count changed.
"""
import collections
import re
import sys


def numbers(path):
    t = open(path).read()
    t = t[t.index(r"\begin{document}"):]
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(label|ref|cite[a-z]*\*?|includegraphics|bibliography|bibliographystyle|url|texttt)(\[[^\]]*\])*\{[^}]*\}", " ", t)
    t = t.replace("{,}", "").replace(r"\,", "")
    return collections.Counter(re.findall(r"(?<![A-Za-z_])\d+(?:\.\d+)?", t))


def main():
    a, b = numbers(sys.argv[1]), numbers(sys.argv[2])
    gone = sorted(set(a) - set(b)); new = sorted(set(b) - set(a))
    changed = {k: (a[k], b[k]) for k in set(a) & set(b) if a[k] != b[k]}
    print(f"distinct numbers: before {len(a)}, after {len(b)}; total occurrences: before {sum(a.values())}, after {sum(b.values())}")
    print("disappeared:", gone)
    print("new:", new)
    print("count changed (before, after):", dict(sorted(changed.items())))


if __name__ == "__main__":
    main()
