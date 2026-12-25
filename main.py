import matrix


def read_matrix():
    print("Enter rows and columns, then each row on its own line.")
    rows, cols = map(int, input("Size: ").split())
    if rows < 1 or cols < 1:
        raise ValueError("size must be at least 1 x 1")
    m = []
    for i in range(rows):
        row = list(map(int, input(f"Row {i + 1}: ").split()))
        if len(row) != cols:
            raise ValueError(f"expected {cols} numbers")
        m.append(row)
    return m


def main():
    try:
        m = read_matrix()
    except ValueError as error:
        print(f"Invalid input: {error}")
        return
    print("Row-wise   :", *matrix.row_wise(m))
    print("Column-wise:", *matrix.column_wise(m))
    print("Zigzag     :", *matrix.zigzag(m))
    print("Spiral     :", *matrix.spiral(m))
    print("Diagonals  :", matrix.anti_diagonals(m))
    print("Transpose  :")
    for row in matrix.transpose(m):
        print(*row)
    if len(m) == len(m[0]):
        print("Diagonal sums:", *matrix.diagonal_sums(m))


if __name__ == "__main__":
    main()
