# 56. Merge Intervals

**Difficulty:** Medium

**Link:** https://leetcode.com/problems/merge-intervals/

**Topics:** Array, Sorting, Quicksort

## Problem

Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals, and return *an array of the non-overlapping intervals that cover all the intervals in the input*.

**Example 1:**

```
**Input:** intervals = [[1,3],[2,6],[8,10],[15,18]]
**Output:** [[1,6],[8,10],[15,18]]
**Explanation:** Since intervals [1,3] and [2,6] overlap, merge them into [1,6].
```

**Example 2:**

```
**Input:** intervals = [[1,4],[4,5]]
**Output:** [[1,5]]
**Explanation:** Intervals [1,4] and [4,5] are considered overlapping.
```

**Example 3:**

```
**Input:** intervals = [[4,7],[1,4]]
**Output:** [[1,7]]
**Explanation:** Intervals [1,4] and [4,7] are considered overlapping.
```

**Constraints:**

- `1 <= intervals.length <= 10^4`
- `intervals[i].length == 2`
- `0 <= start_i <= end_i <= 10^4`

## Solution (python3)

```py
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        intervals.sort()
        s=[]
        s.append(intervals[0])
        for i in range(1,len(intervals)):
            a=s[-1][1]
            b=intervals[i]
            st=b[0]
            en=b[1]
            if st<=a:
                s[-1][1]=max(a,en)
            else:
                s.append([st,en])
        return s
```

*Runtime: 8 ms · Memory: 23.1 MB*

