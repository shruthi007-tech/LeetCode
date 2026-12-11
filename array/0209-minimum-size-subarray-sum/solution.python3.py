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

        