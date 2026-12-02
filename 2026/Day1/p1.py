from collections import Counter
from functools import reduce

def solve(ids):
    counter = Counter(ids)
    A = sorted(counter.keys(), key=lambda x: counter[x], reverse=True)[:3]
    return reduce(lambda x, y: x*int(y), A, 1)

def read_lines(filename):
    with open(filename, 'r') as file:
        lines = [line.strip() for line in file if line.strip()]
    return lines

if __name__ == "__main__":
    filename = 'input.txt'  # Change this to your actual filename
    lines = read_lines(filename)
    result = solve(lines)
    print(result)
    assert(result == 65837772)