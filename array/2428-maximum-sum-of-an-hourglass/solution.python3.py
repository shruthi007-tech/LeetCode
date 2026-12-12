class Solution:
    def maxSum(self, grid: list[list[int]]) -> int:
        row=len(grid)
        colm=len(grid[0])
        ms=0
        for r in range(row-2):
            for c in range(colm-2):
                cs=(grid[r][c]+grid[r][c+1]+grid[r][c+2]+
                   grid[r+2][c]+grid[r+2][c+1]+grid[r+2][c+2]+
                   grid[r+1][c+1])
                ms=max(cs,ms)
        return ms 
            
