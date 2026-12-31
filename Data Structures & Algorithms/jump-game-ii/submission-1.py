class Solution:
    def jump(self, nums: List[int]) -> int:
        def rec(i, nums):
            if len(nums) <= 1:
                return 0
            if i + nums[i] >= len(nums) - 1:
                return 1
            max_jump = nums[i]
            # compute potentials
            new = [a + b for a,b in zip(range(i+1,i+max_jump+1), nums[i+1:i+max_jump+1])]
            print(new, len(nums), i)
            target = max(new)
            for idx, potential in enumerate(new):
                if potential == target:
                    return 1 + rec(idx + i + 1, nums)

        return rec(0,nums)
