def solve(lines):
    m, n = len(lines), len(lines[0])
    res = 0
    for i in range(m - 1):
        for j in range(n - 1):
            if lines[i][j] == '.': continue
            for x in range(i, m):
                for y in range(j + 1, n):
                    if lines[x][y] == '.': continue
                    size, offset = y - j, x - i
                    if i + size >= m or j - offset < 0 or lines[i + size][j - offset] == '.': continue
                    if i + size + offset >= m or j + size - offset < 0 or lines[i + size + offset][j + size - offset] == '.': continue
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
    assert(result == 1115)