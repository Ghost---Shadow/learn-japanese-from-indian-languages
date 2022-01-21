import sys
import os


def _format_file(s):
    max_index = 0
    lines = s.split("\n")
    for line in lines:
        if "=" in line:
            max_index = max(max_index, line.index("="))

    for i, line in enumerate(lines):
        lines[i] = lines[i].strip()
        if "=" in line:
            parts = line.split("=")
            gap = max_index - len(parts[0])
            lines[i] = parts[0] + " " * gap + "=" + parts[1]

    s = "\n".join(lines)

    return s


def format_file(path):
    s = ""
    with open(path, "r", encoding="utf8") as f:
        s = f.read()

    s = _format_file(s)

    with open(path, "w", encoding="utf8") as f:
        f.write(s)


def driver():
    dir_name = sys.argv[1] if len(sys.argv) >= 2 else "./raw/"
    for file_name in os.listdir(dir_name):
        if not file_name.endswith(".txt"):
            continue
        path = dir_name + file_name
        print(path)
        format_file(path)


if __name__ == "__main__":
    driver()
