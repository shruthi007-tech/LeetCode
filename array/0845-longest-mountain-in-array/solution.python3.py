class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        s=0
        ml=0
        while s<len(arr)-1:
            if arr[s]<arr[s+1]:
                fm=s
                l=0
                r=0
                while fm<len(arr)-1 and arr[fm]<arr[fm+1]:
                    l=1
                    fm+=1
                while fm<len(arr)-1 and arr[fm]>arr[fm+1]:
                    r=1
                    fm+=1
                if l==1 and r==1:
                    ml=max(ml,(fm-s)+1)
                s=fm
            else:
                s+=1
        return ml
        