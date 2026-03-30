class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        for course, pre_req in prerequisites:
            adj[course].append(pre_req)
        
        res = []

        visit = set()
        for course in range(numCourses):
            if course not in visit:
                path = set()
                if not self.dfs(course, visit, path, adj, res):
                    return []
        return res

    
    def dfs(self, course, visit, path, adj, res):
        if course in path:
            return False
        
        if course in visit:
            return True
        
        visit.add(course)
        path.add(course)

        for neighbor in adj[course]:
            if not self.dfs(neighbor, visit, path, adj, res):
                return False
        path.remove(course)
        res.append(course)
        return True