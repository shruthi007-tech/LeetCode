class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        d={}
        for num in nums2:
            while stack and num>stack[-1]:
                x=stack.pop()
                d[x]=num
            stack.append(num)
        res=[]
        for num in nums1:
            res.append(d.get(num,-1))
        return res

        