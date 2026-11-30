# 643. Maximum Average Subarray I

**Difficulty:** Easy

**Link:** https://leetcode.com/problems/maximum-average-subarray-i/

**Topics:** Array, Sliding Window

## Problem

You are given an integer array `nums` consisting of `n` elements, and an integer `k`.

Find a contiguous subarray whose **length is equal to** `k` that has the maximum average value and return *this value*. Any answer with a calculation error less than `10^-5` will be accepted.

**Example 1:**

```
**Input:** nums = [1,12,-5,-6,50,3], k = 4
**Output:** 12.75000
**Explanation:** Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
```

**Example 2:**

```
**Input:** nums = [5], k = 1
**Output:** 5.00000
```

**Constraints:**

- `n == nums.length`
- `1 <= k <= n <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Solution (python3)

```py
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sums=sum(nums[:k])
        max_sum=sums
        for i in range(k,len(nums)):
            sums=sums-nums[i-k]+nums[i]
            max_sum=max(max_sum,sums)
        return max_sum/k

        
```

*Runtime: 51 ms · Memory: 28.8 MB*

