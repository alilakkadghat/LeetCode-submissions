class Solution:
    def f(self,i,arr,target,ds,ans):
        # BASE CASE
        if target==0:
            ans.append(ds.copy())
            return
        if i>=len(arr):
            return

        # RECURENCE RELATION
        if target>=arr[i]:  #8>10 false
            ds.append(arr[i])
            self.f(i+1,arr,target-arr[i],ds,ans) #PICK
            ds.pop()
            
        # Skip all duplicates before not-taking
        while(i+1<len(arr) and arr[i+1]==arr[i]):
            i+=1

        self.f(i+1,arr,target,ds,ans) #NOT PICK

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ds=[]
        ans=[]
        candidates.sort()
        self.f(0,candidates,target,ds,ans)
        return ans
