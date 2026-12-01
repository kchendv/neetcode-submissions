class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        costs = [math.inf] * n
        costs[src] = 0
        bfs = set([src])
        # Expand out, whenevr finding a cheaper place then keep visiting
        ind = dict()

        for f in flights:
            if f[0] in ind:
                ind[f[0]][f[1]] = f[2]
            else:
                ind[f[0]] = {f[1]:f[2]}


        for i in range(k+1):
            if not bfs:
                break
            nbfs = set()
            ncosts = costs[:]
            for b in bfs:
                if b in ind:
                    for t, p in ind[b].items():
                        if costs[b] + p < costs[t]:
                            nbfs.add(t)
                            ncosts[t] = costs[b] + p
            bfs = nbfs
            costs = ncosts
        
        if costs[dst] == math.inf:
            return -1
        return costs[dst]

        
