class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        n=len(mat)
        count=0
        for i in range(n):
            for j in range(n):
                if i==j:
                    count+=mat[i][j]
                elif i+j==n-1:
                    count+=mat[i][j]
        return count
