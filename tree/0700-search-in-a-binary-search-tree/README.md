# 700. Search in a Binary Search Tree

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/search-in-a-binary-search-tree/

**Topics:** Tree, Binary Search Tree, Binary Tree

## Problem

You are given the `root` of a binary search tree (BST) and an integer `val`.

Find the node in the BST that the node's value equals `val` and return the subtree rooted with that node. If such a node does not exist, return `null`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/01/12/tree1.jpg)
```
**Input:** root = [4,2,7,1,3], val = 2
**Output:** [2,1,3]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/01/12/tree2.jpg)
```
**Input:** root = [4,2,7,1,3], val = 5
**Output:** []
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 5000]`.
- `1 <= Node.val <= 10^7`
- `root` is a binary search tree.
- `1 <= val <= 10^7`

## Solution (python3)

```py
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        while root and root.val!=val:
            if root.val<val:
                root=root.right
            else:
                root=root.left
        return root
        
        
```

*Runtime: 0 ms · Memory: 20.6 MB*

