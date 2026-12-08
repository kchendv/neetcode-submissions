class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        dfs = [(0,0)]
        M, N = len(s), len(p)

        # Compact the stars
        repeats = []
        newp = ""
        i = 0
        while i < N:
            if i < N-1 and p[i+1]=='*':
                if p[i] == '.':
                    newp += '.*'
                    repeats = []
                elif not(len(repeats) > 0 and repeats[-1] == p[i]):
                    repeats.append(p[i])

                i += 1
            else:
                for r in repeats:
                    newp += r + '*'
                repeats = []
                newp += p[i]
            i += 1
        for r in repeats:
            newp += r + '*'
        p = newp
        N = len(p)
        # print(p)
        while dfs:
            # print(dfs)
            cs, cp = dfs.pop()
            # Check end condition
            if cs == M and cp == N:
                return True
            if cp == N:
                continue

            # Check if star after
            if (N - cp) > 1 and p[cp+1] == '*':
                # If match any
                dfs.append((cs, cp + 2))
                if (cs < M):
                    if p[cp] == '.':
                        for i in range(cs, M+1):
                            dfs.append((i, cp+2))
                    else:
                        i = 0
                        while cs+i < M and s[cs+i] == p[cp]:
                            dfs.append((cs+i+1, cp+2))
                            i += 1
            # Check if dot
            elif cs < M and p[cp] == '.':
                dfs.append((cs+1, cp+1))
            elif cs < M and p[cp] == s[cs]:
                    dfs.append((cs+1, cp+1))

        return False