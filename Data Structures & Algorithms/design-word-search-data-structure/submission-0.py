class TrieNode:
    def __init__(self, is_word=False):
        self.children = {}
        self.is_word = is_word

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_word = True

    def search(self, word: str) -> bool:
        return self.dfs(self.root, 0, word)

    def dfs(self, node, index, word):
        if index == len(word):
            return node.is_word

        c = word[index]
        if c == '.':
            for child in node.children.values():
                if self.dfs(child, index+1, word):
                    return True
            return False
        else:
            if c in node.children:
                return self.dfs(node.children[c], index+1, word)
            return False