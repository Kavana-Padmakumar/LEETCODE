class Solution:
    def decompressRLElist(self, nums: List[int]) -> List[int]:
        result = []
      
        for i in range(0, len(nums), 2):
            frequency = nums[i]      
            value = nums[i + 1]      
          
            for _ in range(frequency):
                result.append(value)
      
        return result
