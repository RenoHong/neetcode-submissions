class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parents = list(range(len(edges) + 1 ) )

        def find(x):
            if parents[x] != x :
                parents[x] = find(parents[x])
            return parents[x]

        for u, v in edges:
            uroot, vroot = find(u), find(v) 
            if uroot != vroot:
                parents[vroot] = uroot
            else:
                return [u, v]
        