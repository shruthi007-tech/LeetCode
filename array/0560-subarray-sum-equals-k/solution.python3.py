class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d={}
        d[0]=1
        count=0
        su=0
        for i in nums:
            su+=i
            a=su-k
            if a in d:
                count+=d[a]
            if su in d:
                d[su]+=1
            else:
                d[su]=1
        return count
            