from collections import deque
class Solution:
    def longestCycle(self, edges: List[int]) -> int:
        n=len(edges)
        adjList = [[] for _ in range(n)]

        for u in range(n):
            if edges[u] != -1:
                adjList[u].append(edges[u])

        visited = [False] * n
        disc = [0] * n
        low = [0] * n

        inStack = [False] * n # We need to remember:which nodes belong to current DFS chain.
        st = deque() #

        timer=[0]
        sccs = []


        def dfs(u):
            visited[u] = True
            timer[0] += 1
            disc[u] = timer[0]
            low[u] = timer[0]

            st.append(u) #node is currently active in DFS recursion.
            inStack[u] = True #

            for v in adjList[u]:
                # Tree Edge
                if not visited[v]:
                    dfs(v)
                    low[u] = min(low[u], low[v])

                elif inStack[v]:
                    low[u] = min(low[u], disc[v])

            # Root node of SCC
            if disc[u] == low[u]:
                scc = []
                while True:
                    node = st.pop()
                    inStack[node] = False
                    scc.append(node)
                    if node == u:
                        break
                sccs.append(scc)


        # Handle disconnected graph
        for i in range(n):
            if not visited[i]:
                dfs(i)
        
        ans=0
       

        for lst in sccs:

            if len(lst) > 1:
                ans = max(ans, len(lst))

            elif edges[lst[0]] == lst[0]:
                ans = max(ans, 1)

        return ans if ans != 0 else -1     
            
