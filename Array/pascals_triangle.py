#FINDING THE ELEMENT IN NTH ROW AND RTH COLUMN 
class Solution:
    def pascalTriangleI(self, r, c):
        den = 1
        res = 1
        num = r - 1

        while den <= (c - 1):
            res = (res * num) // den
            den += 1
            num -= 1

        return res     

#FINDING THE NTH ROW 
class Solution:
    def pascalTriangleII(self, r):  
        ans = 1 
        arr = [1] 
        col = 1
        while col<r:
            ans = ans*(r-col) 
            ans = ans//col 
            arr.append(ans) 
            col+=1 
        return arr     
        
#GENERATING THE NTH ROW 
# class Solution:
    def pascalTriangleIII(self, n):
        out = [] 
        for i in range(1,n+1):
            ans = 1 
            arr = [1] 
            for j in range(1,i):
                ans = ans*(i-j)//j
                arr.append(ans) 
            out.append(arr) 
        return out                     
