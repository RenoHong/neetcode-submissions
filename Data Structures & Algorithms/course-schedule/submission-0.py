class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)] 
        for course, prereq in prerequisites:
            adj[prereq].append(course) 

        states = [0] * numCourses  # 0 not visited 1 visited 2 completed

        def has_circle(u:int) -> bool :
            if states[u] == 1 :
                return True 
            if states[u] == 2 :
                return False 

            states[u] = 1 
            for v in adj[u] :
                if has_circle(v) :
                    return True
            states[u] = 2
            return False 

        return not any( has_circle(u) for u in range(numCourses) )

         

        
        