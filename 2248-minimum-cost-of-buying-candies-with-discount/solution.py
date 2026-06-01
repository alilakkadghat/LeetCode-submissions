class Solution:
    def minimumCost(self, cost: List[int]) -> int:
        cost.sort(reverse=True)
        amt=0
        for i in range(0,len(cost),3):
            amt=amt+cost[i]
            if i+1<len(cost):
                amt+=cost[i+1]
        return amt
        
