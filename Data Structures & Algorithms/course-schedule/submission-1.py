class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        for course, pre_req in prerequisites:
            adj[course].append(pre_req)
        
        visit = set()

        for course in range(numCourses):
            path = set()
            if course not in visit:
                if not self.dfs(course, visit, path, adj):
                    return False
        return len(visit) == numCourses

        
    def dfs(self, course, visit, path, adj):
        if course in path:
            return False
        
        if course in visit:
            return True
        
        visit.add(course)
        path.add(course)

        for pre_req in adj[course]:
            if not self.dfs(pre_req, visit, path, adj):
                return False
        path.remove(course)
        return True