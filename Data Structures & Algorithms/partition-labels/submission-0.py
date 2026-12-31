from collections import Counter
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        counts = Counter(s)
        res = []

        prev = 0
        cur = []
        total = 0 #0

        for i in range(len(s)): 
            ch = s[i]
            if ch in cur:
                total -= 1
            else:
                total += counts[ch] - 1 # add this characters count to total
                cur.append(ch) # add this to characters were watching
            if total == 0 and cur:
                res.append(i+1-prev)
                prev = i+1
                total = 0
                cur = []
        return res
            