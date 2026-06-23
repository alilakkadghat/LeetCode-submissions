class Solution:
    def f(self,i,arr,ds,ans):
        # BASE CASE
        if i>=len(arr):
            ans.append(ds.copy())
            return

        # RECURENCE RELATION
        ds.append(arr[i])
        self.f(i+1,arr,ds,ans) #PICK
        ds.pop()
            
        # Skip all duplicates before not-taking
        while(i+1<len(arr) and arr[i+1]==arr[i]):
            i+=1

        self.f(i+1,arr,ds,ans) #NOT PICK

    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ds=[]
        ans=[]
        nums.sort()
        self.f(0,nums,ds,ans)
        return ans
