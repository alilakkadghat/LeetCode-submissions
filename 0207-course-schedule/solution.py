class Solution:
    def dfs(self,i,adjList,visited,recPath):
        visited[i]=True
        recPath[i]=True
        for x in adjList[i]:  
            if not visited[x]: 
                if self.dfs(x,adjList,visited,recPath):   
                    return True
            elif recPath[x]: 
                return True
                
        recPath[i]=False 
        return False

    def canFinish(self, n: int, prerequisites: List[List[int]]) -> bool:
        visited=[False]*n
        recPath=[False]*n

        adjList= []
        for i in range(n):
            adjList.append([])

        for a,b in prerequisites:
            #b->a
            adjList[b].append(a)

        for i in range(n):
             if not visited[i]: 
                if self.dfs(i,adjList,visited,recPath):   
                    return False
            
        return True

 

    
