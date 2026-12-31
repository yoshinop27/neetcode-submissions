class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        ta,tb,tc = target
        res = [False, False, False]
        for a,b,c in triplets:
            # unusable
            if a > ta or b > tb or c > tc:
                continue
            # containment
            if a == ta:
                res[0] = True
            if b == tb:
                res[1] = True
            if c == tc:
                res[2] = True
        return True if sum(res) == 3 else False
            

        # a triplet cant have target and greater in other slots
        # ta,tb,tc must exist somewhere