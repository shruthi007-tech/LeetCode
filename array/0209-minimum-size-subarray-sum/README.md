# 209. Minimum Size Subarray Sum

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/minimum-size-subarray-sum/

**Topics:** Array, Binary Search, Sliding Window, Prefix Sum

## Problem

Given an array of positive integers `nums` and a positive integer `target`, return *the **minimal length** of a **subarray** whose sum is greater than or equal to* `target`. If there is no such subarray, return `0` instead.

**Example 1:**

```
**Input:** target = 7, nums = [2,3,1,2,4,3]
**Output:** 2
**Explanation:** The subarray [4,3] has the minimal length under the problem constraint.
```

**Example 2:**

```
**Input:** target = 4, nums = [1,4,4]
**Output:** 1
```

**Example 3:**

```
**Input:** target = 11, nums = [1,1,1,1,1,1,1,1]
**Output:** 0
```

**Constraints:**

- `1 <= target <= 10^9`
- `1 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^4`

**Follow up:** If you have figured out the `O(n)` solution, try coding another solution of which the time complexity is `O(n log(n))`.

## Solution (python3)

```py
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        s=0
        su=0
        ml=float("inf")
        for i in range(len(nums)):
            su+=nums[i]
            while su>=target:
                ml=min(ml,(i-s)+1)
                su-=nums[s]
                s+=1
        if ml==float('inf'):
            return 0
        return ml

        
```

*Runtime: 15 ms · Memory: 30.8 MB*

