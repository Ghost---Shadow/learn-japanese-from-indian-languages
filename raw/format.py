import sys
from collections import Counter
import os


def format_file(path):
    s = ""
    with open(path, "r", encoding="utf8") as f:
        s = f.read()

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
