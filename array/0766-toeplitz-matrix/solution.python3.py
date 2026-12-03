class Solution:
    def isToeplitzMatrix(self, matrix: list[list[int]]) -> bool:
        row=len(matrix)
        col=len(matrix[0])
        for i in range (row):
            for j in range(col):
                if i>0 and j>0:

                    if matrix[i][j]!= matrix[i-1][j-1]:
                             return False
            
        return True
        