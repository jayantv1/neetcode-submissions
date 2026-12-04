class Solution:
    def __init__(self):
        self.counter = 0

    def helper(self, node, adj, visited):
        visited[node] = True

        for start in adj[node]:
            if not visited[start]:
                self.helper(start, adj, visited)
        


    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # print(len(edges))
        self.counter = 0
        visited = [False] * n
        adj = [[] for _ in range(n)]
        print(edges)

        for i in range(len(edges)):
            # print(a)
            # print(b)
            adj[edges[i][0]].append(edges[i][1])
            adj[edges[i][1]].append(edges[i][0])
        

        for start in range(n):
            if not visited[start]:
                self.counter += 1
                self.helper(start, adj, visited)

        return self.counter
