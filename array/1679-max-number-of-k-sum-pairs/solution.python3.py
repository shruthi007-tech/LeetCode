class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        freq={}
        count=0
        for num in nums:
            compliment=k-num
            if compliment in freq and freq[compliment]>0:
                count+=1
                freq[compliment]-=1
            else:

                if num in freq:
                    freq[num]+=1
                else:
                    freq[num]=1
        return count


        