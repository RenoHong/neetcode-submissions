class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != n - 1:
            return False

        visited = set()
        adj = [[] for _ in range(n)]

        for u, v in edges :
            adj[u].append(v)
            adj[v].append(u)

        def isTree(node, parent) :
            if node in visited :
                return False

            visited.add(node)

            for neighbor in adj[node]:
                if neighbor != parent and not isTree(neighbor, node) :
                    return False

            return True

        return isTree(0, -1) and len(visited) == n
            
