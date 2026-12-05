#Set Matrix Zeros


matrix = [[1, 2, 3, 4],
          [5, 0, 7, 8],
          [9, 10, 0, 12],
          [13, 14, 4, 16]]


def mark_infinity(matrix, row, col):
    rows = len(matrix)
    cols = len(matrix[0])

    # mark the whole column (skip original zeros)
    for i in range(rows):
        if matrix[i][col] != 0:
            matrix[i][col] = float("inf")

    # mark the whole row (skip original zeros)
    for j in range(cols):
        if matrix[row][j] != 0:
            matrix[row][j] = float("inf")


def setzeros(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    # Step 1: for every original zero, mark its row and column
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == 0:
                mark_infinity(matrix, i, j)

    # Step 2: convert all inf to 0
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == float("inf"):
                matrix[i][j] = 0


setzeros(matrix)

for row in matrix:
    print(*row)
    
# Time Complexity: O(m*n) where m is the number of rows and n is the number of columns
# Space Complexity: O(1) as we are modifying the matrix in place

# Optimized Approach

def set_zeroes(matrix):
    r = len(matrix)
    c = len(matrix[0])

    row_track = [0 for _ in range(r)]
    col_track = [0 for _ in range(c)]

    for i in range(r):
        for j in range(c):
            if matrix[i][j] == 0:
                row_track[i] = -1
                col_track[j] = -1

    for i in range(r):
        for j in range(c):
            if row_track[i] == -1 or col_track[j] == -1:
                matrix[i][j] = 0

    print("After setting zeros in the matrix:")
    for row in matrix:
        print(row)

matrix = [[1, 2, 3, 4],
          [5, 0, 7, 8],
          [9, 10, 0, 12],
          [13, 14, 4, 16]]

set_zeroes(matrix)

# Time Complexity: O(m*n) where m is the number of rows and n is the number of columns
# Space Complexity: O(m+n) where m is the number of rows and n is the number of columns