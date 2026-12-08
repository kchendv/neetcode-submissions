class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        class Node:
            def __init__(self):
                self.end = False
                self.c = dict()
    
        self.s = s
        self.N = len(s)


        root = Node()
        for word in wordDict:
            cur = root
            for w in word:
                if w not in cur.c:
                    cur.c[w] = Node()
                cur = cur.c[w]
            cur.end = True


        self.root = root
        self.seen = dict()
        return self.find(0)
    def find(self, i):
        if i == self.N:
            return True
        if i in self.seen:
            return self.seen[i]
        
        # Find all word matches
        cur = self.root
        cands = []
        for j in range(i, self.N):
            if self.s[j] in cur.c:
                cur = cur.c[self.s[j]]
                if cur.end:
                    cands.append(j+1)
            else:
                break
        C = len(cands)
        for k in range(C):
            if self.find(cands[C-1-k]):
                self.seen[i] = True
                return True
        self.seen[i] = False
        return False