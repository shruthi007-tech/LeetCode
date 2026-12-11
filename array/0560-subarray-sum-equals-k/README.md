# 560. Subarray Sum Equals K

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/subarray-sum-equals-k/

**Topics:** Array, Hash Table, Prefix Sum

## Problem

Given an array of integers `nums` and an integer `k`, return *the total number of subarrays whose sum equals to* `k`.

A subarray is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
**Input:** nums = [1,1,1], k = 2
**Output:** 2
```

**Example 2:**

```
**Input:** nums = [1,2,3], k = 3
**Output:** 2
```

**Constraints:**

- `1 <= nums.length <= 2 * 10^4`
- `-1000 <= nums[i] <= 1000`
- `-10^7 <= k <= 10^7`

## Solution (python3)

```py
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        dic={}
        dic[0]=1
        count=0
        su=0
        for val in nums:
            su+=val
            ps=su-k
            if ps in dic:
                count+=dic[ps]
            if su in dic:
                dic[su]+=1
            else:
                dic[su]=1
        return count


        
```

*Runtime: 27 ms · Memory: 21.9 MB*

