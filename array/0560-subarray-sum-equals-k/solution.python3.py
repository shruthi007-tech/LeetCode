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


        