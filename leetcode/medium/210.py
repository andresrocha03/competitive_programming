class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        #build graph as adjacency list
        adj_list = {i: [] for i in range(numCourses)}
       
        for prereq in prerequisites:
            adj_list[prereq[1]].append(prereq[0])

        valid_order = []
        states = {i: 0 for i in range(numCourses)}

        def dfs(i: int)->bool:
            if states[i] == 1: #it means that a cycle was detected
                return False    
            
            if states[i] == 2:
                return True
            
            states[i] = 1
            for course in adj_list[i]:
                if not dfs(course):
                    return False
            
            states[i] = 2
            valid_order.append(i)
            return True


        for course in range(numCourses):
            if not dfs(course):
                return []

        return valid_order[::-1]
