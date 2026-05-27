from collections import deque
class Solution:
    def findOrder(self, n: int, prerequisites: List[List[int]]) -> List[int]:
        indegree=[0]*n
        ans=[]
        q=deque()

        adjList= []
        for i in range(n):
            adjList.append([])

        for a,b in prerequisites:
            #b->a
            indegree[a]+=1
            adjList[b].append(a)


        for i in range(n):
            if indegree[i]==0:
                ans.append(i)
                q.append(i)

        while len(q)>0:
            front=q.popleft()
            for neighbor in adjList[front]:
                indegree[neighbor]-=1
                if indegree[neighbor]==0:
                    ans.append(neighbor)
                    q.append(neighbor)

        if len(ans)==n:
            return ans
        else :
            return []

 

    
