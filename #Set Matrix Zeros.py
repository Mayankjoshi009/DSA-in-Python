#Set Matrix Zeros

matrix = [[1, 2, 3, 4],
          [5, 0, 7, 8],
          [9, 10, 11, 12],
          [13, 14, 0, 16]]



def mark_infinity(matrix,row,col):
    rows = len(matrix)
    cols = len(matrix[0])
    for i in (0,rows):
        if matrix[i][col]!=0:
            matrix[i][col]=float("inf")
    for j in range (0,cols):
        if matrix [row][j]!=0:
            matrix[row][j]=float("inf")
                
