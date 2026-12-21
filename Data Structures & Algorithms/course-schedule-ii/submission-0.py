class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [ [] for _ in range(numCourses)] 
        res = [] 

        states =[0] * numCourses 

        for c, req in prerequisites :
            adj[req].append(c)

        def has_circle(u : int, res) -> bool :
            if states[u] == 1 :
                res = [] 
                return True 
            if states[u] == 2:
                return False 

            states[u] = 1

            for v in adj[u] :
                if has_circle(v, res) :
                    return True

            states[u] = 2
            res.append(u) 
            return False 


        if not any(has_circle(u, res) for u in range(numCourses)) :
            return res[::-1]
        else:
            return []
                    
