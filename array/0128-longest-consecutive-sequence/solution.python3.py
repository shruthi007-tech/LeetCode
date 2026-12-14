class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        st = set(nums)
        ml = 0

        for num in st:
            if num-1 not in st:
                count = 1
                while num+count in st:
                    count += 1

                ml = max(ml, count)

        return ml
        