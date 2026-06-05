class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        freq={}
        ans=[]

        for n in nums:
            if n not in freq:
                freq[n] = 1
            else:
                freq[n] += 1
        
        duplicate = -1
        missing = -1
        
        for i in range(1, len(nums) + 1):
            if i in freq and freq[i] > 1:
                duplicate = i
            elif i not in freq:
                missing = i
                
        return [duplicate, missing]
        


