class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c: set() for word in words for c in word}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]
            min_len = min(len(w1), len(w2))

            if w1 > w2 and w1[:min_len] == w2[:min_len]:
                return ""

            for j in range(min_len):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break
            
        visit = set()
        res = []
        
        for char in adj:
            path = set()
            if self.dfs(char, visit, path, adj, res):
                return ""
        
        res.reverse()
        return "".join(c for c in res)

    def dfs(self, char, visit, path, adj, res):
            if char in path:
                return True
            if char in visit:
                return False
            
            visit.add(char)
            path.add(char)
            for neighbor in adj[char]:
                if self.dfs(neighbor, visit, path, adj, res):
                    return True
            path.remove(char)
            res.append(char)
            return False
