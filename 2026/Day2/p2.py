from collections import Counter

def solve(lines):
    counter = Counter(lines[0])
    res = counter['r']*6

    C = ['r', 'o', 'y', 'g', 'b', 'v']
    j = 0
    for i, c in enumerate(C):
        if c in counter:
            j = i
    res += j

    for i in range(len(C) - 1, 0, -1):
        c = C[i]
        if c not in counter: continue

        if i != j:
            res += 6 - j + i
            j = i
        res += (counter[c] - 1)*6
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
    assert(result == 6367)