class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        def dfs(node,graph,color,col): 
            color[node]=col
            for neighbor in graph[node]:
                if color[neighbor] == -1:
                    if dfs(neighbor,graph,color,1-col) is False:
                        return False
                    
                elif color[neighbor]==col:
                    return False
            return True   
            
        n= len(graph)
        color=[-1]*n
        for i in range(n):
            if color[i]==-1:
                if dfs(i,graph,color,0) is False:
                    return False

        return True

