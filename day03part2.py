from sys import stdin

def get_input() -> list[list[str]]:
    return [list(line.strip()) for line in stdin]

def solve(grid: list[list[str]]):
    n = len(grid)
    m = len(grid[0])
    k = min(n, m)

    count = 0
    for d in range(1, k):
        for r in range(n - d):
            for c in range(m - d):
                for x in range(d):
                    cond =  grid[r][c+x] == '#' \
                        and grid[r+x][c+d] == '#' \
                        and grid[r+d-x][c] == '#' \
                        and grid[r+d][c+d-x] == '#'
                    if cond:
                        count += 1

    return count

if __name__ == '__main__':
    print(solve(get_input()))

