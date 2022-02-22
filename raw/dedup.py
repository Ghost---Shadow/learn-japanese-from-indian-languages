import sys
import os
from collections import Counter


def find_dup(file_name):
    dups = set()
    with open(file_name, "r", encoding="utf8") as f:
        lines = f.read().split("\n")

        for i, _ in enumerate(lines):
            if "=" in lines[i]:
                lines[i] = lines[i].split("=")[0].strip()
            else:
                lines[i] = lines[i].strip()

        lines = filter(lambda x: len(x), lines)

        counts = Counter(lines)

        for c in counts:
            if counts[c] > 1:
                dups.add(c)
                print(c, counts[c])

    return dups


def move_dups(dups, file_name):
    clean_lines = list(map(lambda x: f"{x} = ", dups))
    with open(file_name, "r", encoding="utf8") as f:
        lines = f.read().split("\n")

        for i, _ in enumerate(lines):
            if "=" in lines[i]:
                clean_lines.append(lines[i])
            else:
                if lines[i].strip() not in dups:
                    clean_lines.append(lines[i])

    with open(file_name, "w", encoding="utf8") as f:
        f.write("\n".join(clean_lines))


def driver():
    dir_name = sys.argv[1] if len(sys.argv) >= 2 else "./raw/"
    for file_name in os.listdir(dir_name):
        if not file_name.endswith(".txt"):
            continue
        full_path = dir_name + file_name
        print(full_path)
        dups = find_dup(full_path)
        move_dups(dups, full_path)


if __name__ == "__main__":
    driver()
