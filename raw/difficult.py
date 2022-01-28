import sys
import os


def _extract_known_words(d, path):
    with open(path, "r", encoding="utf8") as f:
        s = f.read()

    lines = s.split("\n")
    for line in lines:
        if "=" in line and "?" not in line:
            key = line.split("=")[0].strip()
            if key in d:
                d[key]["seen"] = True
            else:
                d[key] = {"v": line, "seen": False}


def _dump_duplicates(d):
    lines = []
    for k in d:
        if d[k]["seen"]:
            lines.append(d[k]["v"])

    with open("./raw/difficult.txt", "w", encoding="utf8") as f:
        f.write("\n".join(lines) + "\n")


def driver():
    dir_name = sys.argv[1] if len(sys.argv) >= 2 else "./raw/"
    d = {}
    blacklist = ["difficult.txt", "common.txt", "raw.txt"]
    for file_name in os.listdir(dir_name):
        if file_name in blacklist:
            continue
        if not file_name.endswith(".txt"):
            continue
        path = dir_name + file_name
        print(path)
        _extract_known_words(d, path)
    _dump_duplicates(d)


if __name__ == "__main__":
    driver()
