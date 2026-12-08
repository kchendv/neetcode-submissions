class Solution:
    def partition(self, s: str) -> List[List[str]]:
        final = []
        if s == '':
            return [[]]
        for i in range(len(s)):
            x = s[:i+1]
            if x == x[::-1]:
                pieces = self.partition(s[i+1:])
                for p in pieces:
                    final.append([x]+p)


        return final