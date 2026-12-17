# 101. Symmetric Tree

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/symmetric-tree/

**Topics:** Tree, Depth-First Search, Breadth-First Search, Binary Tree

## Problem

Given the `root` of a binary tree, *check whether it is a mirror of itself* (i.e., symmetric around its center).

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/02/19/symtree1.jpg)
```
**Input:** root = [1,2,2,3,4,4,3]
**Output:** true
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/02/19/symtree2.jpg)
```
**Input:** root = [1,2,2,null,3,null,3]
**Output:** false
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 1000]`.
- `-100 <= Node.val <= 100`

**Follow up:** Could you solve it both recursively and iteratively?

## Solution (python3)

```py
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def check(l,r):
            if (l==None and r==None):
              return True
            if (l==None or r==None):
              return False
            if (l.val!=r.val):
              return False
            return check(l.left,r.right) and check(l.right,r.left)
        return check(root.left,root.right) if root else True
        
```

*Runtime: 0 ms · Memory: 19.3 MB*

