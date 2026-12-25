class Solution:
    def sumZero(self, n: int) -> List[int]:
        
        result = []
      
       
        for i in range(n >> 1):
            
            result.append(i + 1)
            
            result.append(-(i + 1))
      
        
        if n & 1:
            result.append(0)
          
        return result
