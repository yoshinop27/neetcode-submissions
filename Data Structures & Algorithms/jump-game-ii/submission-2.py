class Solution:
    def jump(self, nums: List[int]) -> int:
        def rec(i, nums):
            if len(nums) <= 1:
                return 0
            print
            if i + nums[i] >= len(nums) - 1:
                return 1
            max_jump = nums[i]
            # compute potentials
            best = max(range(i+1, i+max_jump+1), key=lambda k: k+nums[k])
            return 1 + rec(best, nums)

        return rec(0,nums)
