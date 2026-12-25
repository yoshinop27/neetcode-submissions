class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        heads = list(range(n))
        def find(x):
            while heads[x] != x:
                heads[x] = heads[heads[x]]
                x = heads[x]
            return x
        
        for left, right in edges:
            # find the component right belongs to
            head_l, head_r = find(left), find(right)
            # check for membership
            if head_l == head_r:
                continue
            heads[head_r] = head_l
            
        # count number of components
        res = set()
        for entry in heads:
            res.add(find(entry))
        return len(res)

