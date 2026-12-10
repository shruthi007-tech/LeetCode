class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        i=0
        ci=0
        ml=0
        while ci<len(arr)-1:
            if arr[ci]<arr[ci+1]:
                fm=ci
                li=0
                ri=0
                while fm<len(arr)-1 and arr[fm]<arr[fm+1]:
                    li=1
                    fm+=1
                while fm<len(arr)-1 and arr[fm]>arr[fm+1]:
                    ri=1
                    fm+=1
                if ri==1 and li==1:
                    ml=max(ml,(fm-ci)+1)
                ci=fm
            else:
                ci+=1
        return ml

        