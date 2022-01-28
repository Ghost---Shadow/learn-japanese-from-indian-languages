import sys
import os


def _format_file(s):
    max_index = 0
    lines = s.split("\n")
    for line in lines:
        if "=" in line:
            equals_index = len(line.split("=")[0].strip())
            max_index = max(max_index, equals_index)

    for i, line in enumerate(lines):
        lines[i] = lines[i].strip()
        if "=" in line:
            parts = line.split("=")
            part_0 = parts[0].strip()
            part_1 = parts[1].strip()
            gap = max_index - len(part_0) + 1
            lines[i] = part_0 + " " * gap + "= " + part_1
            lines[i] = lines[i]

    s = "\n".join(lines)

    return s


def _sort(s):
    lines = s.split("\n")

    result = []
    for line in lines:
        if len(line.strip()) == 0:
            continue
        if "=" in line:
            result.append(line.split("="))
        else:
            result.append([line])

    def _extract_key(arr):
        if len(arr) == 2:
            if "?" in arr[1]:
                if len(arr[1].strip()) > 1:
                    return "2" + arr[1]
                else:
                    return "1" + arr[0]
            if len(arr[1].strip()) == 0:
                return "0" + arr[0]
            return "3" + arr[1]

        return "4" + arr[0]

    def _mapper(arr):
        if len(arr) == 2:
            return "=".join(arr)
        return arr[0]

    # result = sorted(result, _extract_key)
    result.sort(key=_extract_key)
    result = list(map(_mapper, result))

    return "\n".join(result) + "\n"


def format_file(path):
    s = ""
    with open(path, "r", encoding="utf8") as f:
        s = f.read().lower()

    s = _sort(s)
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
