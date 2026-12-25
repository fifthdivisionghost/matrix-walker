"""Ways to walk and reshape a 2-D list."""


def row_wise(m):
    return [x for row in m for x in row]


def column_wise(m):
    return [m[i][j] for j in range(len(m[0])) for i in range(len(m))]


def transpose(m):
    return [[m[i][j] for i in range(len(m))] for j in range(len(m[0]))]


def rotate_clockwise(m):
    return transpose(m[::-1])


def zigzag(m):
    result = []
    for i, row in enumerate(m):
        result.extend(row if i % 2 == 0 else row[::-1])
    return result


def spiral(m):
    result = []
    top, bottom, left, right = 0, len(m) - 1, 0, len(m[0]) - 1
    while top <= bottom and left <= right:
        for j in range(left, right + 1):
            result.append(m[top][j])
        top += 1
        for i in range(top, bottom + 1):
            result.append(m[i][right])
        right -= 1
        if top <= bottom:
            for j in range(right, left - 1, -1):
                result.append(m[bottom][j])
            bottom -= 1
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(m[i][left])
            left += 1
    return result


def anti_diagonals(m):
    """Values grouped by i + j, each group read from top to bottom."""
    rows, cols = len(m), len(m[0])
    groups = []
    for s in range(rows + cols - 1):
        groups.append([m[i][s - i] for i in range(rows) if 0 <= s - i < cols])
    return groups


def diagonal_sums(m):
    n = len(m)
    main = sum(m[i][i] for i in range(n))
    other = sum(m[i][n - 1 - i] for i in range(n))
    return main, other
