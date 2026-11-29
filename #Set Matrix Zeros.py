#Set Matrix Zeros

matrix = [[1, 2, 3, 4],
          [5, 0, 7, 8],
          [9, 10, 11, 12],
          [13, 14, 0, 16]]

rows = len(matrix)
cols = len(matrix[0])

zero_rows = set()
zero_cols = set()

# Step 1: find the zeros
for i in range(rows):
    for j in range(cols):
        if matrix[i][j] == 0:
            zero_rows.add(i)
            zero_cols.add(j)

# Step 2: set rows and columns to zero
for i in range(rows):
    for j in range(cols):
        if i in zero_rows or j in zero_cols:
            matrix[i][j] = 0

for row in matrix:
    print(*row)