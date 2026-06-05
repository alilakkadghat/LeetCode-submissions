class Solution:
    def quick_sort(self, nums: List[int]) -> List[int]:
        # Base case
        if len(nums)<=1:
            return nums
        
        #Recursive case
        pivot = random.choice(nums)
        
        left=[x for x in nums if x<pivot]
        middle=[x for x in nums if x==pivot]
        right=[x for x in nums if x>pivot]

        return self.quick_sort(left)+middle+self.quick_sort(right)
    def sortArray(self, nums: List[int]) -> List[int]:
        return self.quick_sort(nums)
