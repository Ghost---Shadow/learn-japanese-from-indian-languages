import sys
from collections import Counter
import os


def extract_unknown_words(path):
    with open(path, "r", encoding="utf8") as f:
        lines = f.read().split("\n")

        unknowns = []

        for i, _ in enumerate(lines):
            if not "=" in lines[i]:
                unknowns.append(lines[i].strip())

        unknowns = filter(lambda x: len(x), unknowns)

    return unknowns


def find_dup(words):
    counts = Counter(words)

    dups = set()

    for c in counts:
        if counts[c] > 1:
            dups.add(c)

    with open("raw/common.txt", "r", encoding="utf8") as f:
        existing = f.readlines()

        for w in existing:
            if "=" in w:
                w = w.split("=")[0]
            w = w.strip()
            if w in dups:
                dups.remove(w)

    with open("raw/common.txt", "a", encoding="utf8") as f:
        for d in dups:
            print(d, counts[d])
            f.write(f"{d} = \n")


def driver():
    dir_name = sys.argv[1] if len(sys.argv) >= 2 else "./raw/"
    words = []
    for file_name in os.listdir(dir_name):
        if not file_name.endswith(".txt"):
            continue
        path = dir_name + file_name
        print(path)
        words += extract_unknown_words(path)
    find_dup(words)


if __name__ == "__main__":
    driver()
