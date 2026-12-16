class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        dtl = {
            2: 'abc',
            3: 'def',
            4: 'ghi',
            5: 'jkl',
            6: 'mno',
            7: 'pqrs',
            8: 'tuv',
            9: 'wxyz',
        }

        if not digits:
            return []
        s = ['']
        res = []
        while s: 
            cur = s.pop() 
            curlen = len(cur) 
            if curlen == len(digits): 
                res.append(cur)
            else:
                digit = digits[curlen] 
                options = dtl[int(digit)] 
                for opt in options:
                    new = cur + opt 
                    s.append(new)
        return res





