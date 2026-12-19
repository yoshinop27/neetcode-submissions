from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # tree is an acyclic connected graph = n-1 edges, no cycles
        # > n-1 edges = cycle < n-1 edges not connected 
        # n-1 edges -> every node is part of edge set
        if len(edges) != n-1: 
            return False
        nodes = set()
        graph = defaultdict(list)
        for st, end in edges:
            graph[st].append(end)
            graph[end].append(st)
        seen = set()
        q = []
        q.append(0)
        while q:
            cur = q.pop(0)
            seen.add(cur)
            for neighbor in graph[cur]:
                if neighbor in seen:
                    continue
                q.append(neighbor)
        return len(seen) == n
             
