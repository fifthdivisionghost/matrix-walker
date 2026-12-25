import unittest

import matrix

M = [[1, 2, 3, 4], [10, 11, 12, 5], [9, 8, 7, 6]]


class MatrixTests(unittest.TestCase):
    def test_spiral(self):
        self.assertEqual(matrix.spiral(M), list(range(1, 13)))
        self.assertEqual(matrix.spiral([[1, 2, 3]]), [1, 2, 3])
        self.assertEqual(matrix.spiral([[1], [2], [3]]), [1, 2, 3])

    def test_walks(self):
        m = [[1, 2], [3, 4]]
        self.assertEqual(matrix.row_wise(m), [1, 2, 3, 4])
        self.assertEqual(matrix.column_wise(m), [1, 3, 2, 4])
        self.assertEqual(matrix.zigzag(m), [1, 2, 4, 3])
        self.assertEqual(matrix.anti_diagonals(m), [[1], [2, 3], [4]])

    def test_reshape_and_sums(self):
        self.assertEqual(matrix.transpose([[1, 2, 3]]), [[1], [2], [3]])
        self.assertEqual(matrix.rotate_clockwise([[1, 2], [3, 4]]), [[3, 1], [4, 2]])
        self.assertEqual(matrix.diagonal_sums([[1, 2], [3, 4]]), (5, 5))


if __name__ == "__main__":
    unittest.main()
