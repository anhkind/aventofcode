def pattern(size, line):
    s = list(line)
    for i in range(size):
        S = set()
        for j in range(i, len(s), size):
            S.add(s[j])
            if len(S) > 2: return False
            if len(S) == 2 and '?' not in S: return False
    return True

def solve(lines):
    res = 0
    for line in lines:
        for size in range(1, len(line) + 1):
            if pattern(size, line):
                res += size
                break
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
    assert(result == 8029)