class Solution:
    # recusive  technique of take or not take to find subsequnce of target sum only
    def  f(self,i,Qlst,anslst,summ,target,n,res):
        #base case
        if i == n or summ > target:#Added a condition sum>target so that the loop doesnt go infinitly 
            if summ == target:
                res.append(anslst[:])
            return

        anslst.append(Qlst[i])
        summ+=Qlst[i]
        self.f(i,Qlst,anslst,summ,target,n,res) # take
        
        anslst.pop()
        summ-=Qlst[i]
        self.f(i+1,Qlst,anslst,summ,target,n,res) # not take

    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        anslst=[]
        res=[]
        n=len(candidates)
        self.f(0,candidates,anslst,0,target,n,res)
        return res
