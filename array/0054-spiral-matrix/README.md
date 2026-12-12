# 54. Spiral Matrix

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/spiral-matrix/

**Topics:** Array, Matrix, Simulation

## Problem

Given an `m x n` `matrix`, return *all elements of the* `matrix` *in spiral order*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/11/13/spiral1.jpg)
```
**Input:** matrix = [[1,2,3],[4,5,6],[7,8,9]]
**Output:** [1,2,3,6,9,8,7,4,5]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/11/13/spiral.jpg)
```
**Input:** matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
**Output:** [1,2,3,4,8,12,11,10,9,5,6,7]
```

**Constraints:**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 10`
- `-100 <= matrix[i][j] <= 100`

## Solution (python3)

```py
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        tr=0
        br=len(matrix)-1
        lc=0
        rc=len(matrix[0])-1
        l=[]
        while tr<=br and lc<=rc:
            for c in range(lc,rc+1):
                l.append(matrix[tr][c])
            tr+=1
            for r in range(tr,br+1):
                l.append(matrix[r][rc])
            rc-=1
            if tr<=br:
                for c in range(rc,lc-1,-1):
                    l.append(matrix[br][c])
                br-=1
            
            if lc<=rc:
                for r in range(br,tr-1,-1):
                    l.append(matrix[r][lc])
                lc+=1
        return l
                
            

            

        
```

*Runtime: 0 ms · Memory: 19.1 MB*

