class Solution:
    def trap(self, height: list[int]) -> int:
        tw=0
        ls=[]
        ls.append(height[0])
        for i in range(1,len(height)):
            ls.append(max(height[i],ls[i-1]))
        
        rs=[]
        rs.append(height[len(height)-1])
        for i in range(len(height)-2,-1,-1):
            rs.insert(0,max(height[i],rs[0]))
        
        for ind in range(len(height)):
            lmax=ls[ind]
            rmax=rs[ind]
            br=min(lmax,rmax)
            cw=br-height[ind]
            tw+=cw
        return tw
        