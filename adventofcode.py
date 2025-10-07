# part1_xmas.py
def load_lines(path="input.txt"):
    with open(path, "r", encoding="utf-8") as fin:
        return fin.read().strip().split("\n")

def count_xmas_lines(lines):
    n, m = len(lines), len(lines[0])
    directions = [(dx, dy) for dx in (-1, 0, 1)
                           for dy in (-1, 0, 1)
                           if not (dx == 0 and dy == 0)]

    def has_xmas(i, j, d):
        dx, dy = d
        for k, ch in enumerate("XMAS"):
            ii = i + k * dx
            jj = j + k * dy
            if not (0 <= ii < n and 0 <= jj < m):
                return False
            if lines[ii][jj] != ch:
                return False
        return True

    count = 0
    for i in range(n):
        for j in range(m):
            for d in directions:
                if has_xmas(i, j, d):
                    count += 1
    return count

def main():
    lines = load_lines("input.txt")
    total = count_xmas_lines(lines)
    print(total)

if __name__ == "__main__":
    main()
