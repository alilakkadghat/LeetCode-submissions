class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        adjList= []

        for i in range(n):
            adjList.append([])

        for edge in connections:
            x=edge[0]
            y=edge[1]
            adjList[x].append(y)
            adjList[y].append(x)    

        visited=[False]*n
        time=0
        dt=[0]*n
        low=[0]*n
        bridge=[]

        def dfs(u,parent,adjList,visited):
            nonlocal time
            visited[u]=True
            time+=1
            dt[u]=time
            low[u]=time

            for v in adjList[u]:
                if not visited[v]:
                    dfs(v,u,adjList,visited)
                    low[u]=min(low[u],low[v])
                    if low[v]>dt[u]:
                        bridge.append([u,v])

                elif v != parent:
                    low[u]=min(low[u],dt[v])


        for i in range(n):
            if not visited[i]:
                dfs(i,-1,adjList,visited)
        return bridge

