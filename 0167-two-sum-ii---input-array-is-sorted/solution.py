class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}

        for i in range(len(nums)):
            rem=target-nums[i]
            if rem in dic:
                return [dic[rem]+1,i+1] #return the index of rem stored in dict and the current index

            dic[nums[i]]=i
