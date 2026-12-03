def solve(lines):
    m, n = len(lines), len(lines[0])
    res = 0
    for i in range(m - 1):
        for j in range(n - 1):
            if lines[i][j] == '.': continue
            for size in range(1, min(m - i, n - j)):
                if lines[i + size][j] == '.': continue
                if lines[i][j + size] == '.': continue
                if lines[i + size][j + size] == '.': continue
                res += 1
    return res

def read_lines(filename):
    with open(filename, 'r') as file:
        lines = [line.strip() for line in file if line.strip()]
    return lines

if __name__ == "__main__":
    filename = 'input.txt'  # Change this to your actual filename
    lines = read_lines(filename)
    result = solve(lines)
    print(result)
    assert(result == 290)