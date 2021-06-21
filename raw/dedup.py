import sys
import os
from collections import Counter


def find_dup(file_name):
    with open(file_name) as f:
        lines = f.read().split('\n')

        for i, _ in enumerate(lines):
            if '=' in lines[i]:
                lines[i] = lines[i].split('=')[0].strip()
            else:
                lines[i] = lines[i].strip()

        lines = filter(lambda x: len(x), lines)

        counts = Counter(lines)

        for c in counts:
            if counts[c] > 1:
                print(c, counts[c])


def driver():
    dir_name = sys.argv[1] if len(sys.argv) >= 2 else './raw/'
    for file_name in os.listdir(dir_name):
        if file_name.endswith('.py'):
            continue
        print(dir_name+file_name)
        find_dup(dir_name+file_name)


if __name__ == '__main__':
    driver()
