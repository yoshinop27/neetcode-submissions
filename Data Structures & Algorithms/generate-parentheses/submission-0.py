class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        s = []
        s.append(['',n,n])
        while s:
            cur, left, right = s.pop(0)
            # base cases
            if left + right == 0:
                res.append(cur)
                continue
            if left == 0:
                s.append([cur+')', left, right -1])
                continue
            if left < right:
                s.append([cur + ')', left, right-1])
            s.append([cur + '(', left-1, right])
        return res
            