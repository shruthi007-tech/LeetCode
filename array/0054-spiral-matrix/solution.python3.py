class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        tr=0
        br=len(matrix)-1
        lc=0
        rc=len(matrix[0])-1
        l=[]
        while tr<=br and lc<=rc:
            for c in range(lc,rc+1):
                l.append(matrix[tr][c])
            tr+=1
            for r in range(tr,br+1):
                l.append(matrix[r][rc])
            rc-=1
            if tr<=br:
                for c in range(rc,lc-1,-1):
                    l.append(matrix[br][c])
                br-=1
            
            if lc<=rc:
                for r in range(br,tr-1,-1):
                    l.append(matrix[r][lc])
                lc+=1
        return l
                
            

            

        