class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = n 
        parents = list(range(n))

        def find(x):
            if parents[x] != x:
                parents[x] = find(parents[x])
            return parents[x]

        for u, v in edges:
            pu, pv = find(u), find(v) ;
            if pu != pv :
                parents[pv] = pu
                count -= 1

        return count 

        
 


        
