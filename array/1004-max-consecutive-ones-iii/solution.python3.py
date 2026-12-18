class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left=0
        zero_count=0
        max_len=0
        for right in range(len(nums)):
            if nums[right]==0:
                zero_count+=1
            while zero_count>k:
                if nums[left]==0:
                    zero_count-=1
                left+=1
            length=right-left+1
            max_len=max(max_len,length)
        return max_len

        """First we remove elements from the left until zero_count becomes ≤ k. Only then we calculate length."""