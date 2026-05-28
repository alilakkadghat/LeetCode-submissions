class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        total_subset=1<<n
        result=[]
        for i in range(total_subset):
            lst=[]
            for j in range(n):
                if (i & (1<<j))!=0:
                    lst.append(nums[j])
            result.append(lst)
        return result
