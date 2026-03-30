class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj = defaultdict(list)
        for pre_req, course in prerequisites:
            adj[course].append(pre_req)
        
        res = []
        for pre_req, course in queries:
            visit = set()
            if self.search(course, pre_req, adj, visit):
                res.append(True)
            else:
                res.append(False)
        return res

    def search(self, course, pre_req, adj, visit):
        if course in visit:
            return False
        
        visit.add(course)

        for neighbor in adj[course]:
            if pre_req == neighbor:
                return True
            if self.search(neighbor, pre_req, adj, visit):
                return True
        return False