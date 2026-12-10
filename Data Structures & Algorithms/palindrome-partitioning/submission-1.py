class Solution:
    def partition(self, s: str) -> List[List[str]]:

        # start at each element -> need a path to place it in, index
        def recurse(path, idx):
            if idx >= len(s):
                if check_palindrome(path[-1]):
                    return [path[:]]
                return []
            res = []
            # stop string case
            if check_palindrome(path[-1]):
                path.append(s[idx])
                res += recurse(path, idx + 1)
                path.pop()
            # undo our deciscion to stop the string
            path[-1] = path[-1] + s[idx]
            # all palindromes continuing the string : append all solutions
            res += recurse(path, idx + 1)
            path[-1] = path[-1][:-1]

            return res

        # check palindrome
        def check_palindrome(s: str) -> bool:
            left = 0
            right = len(s) - 1
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
        
        return recurse([s[0]],1)