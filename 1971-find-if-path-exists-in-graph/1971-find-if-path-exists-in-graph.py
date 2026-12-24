class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        adj=[[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visited=[False]*n
        def dfs(node):
            visited[node]=True
            for neigh in adj[node]:
                if not visited[neigh]:
                    dfs(neigh)
        dfs(source)
        return visited[destination]