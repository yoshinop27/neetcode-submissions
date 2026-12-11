class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort intervals
        intervals.sort()
        # find merges
        i = 0
        while i < len(intervals) - 1:
            next_s, next_e = intervals[i + 1]
            cur_s, cur_e = intervals[i]
            if next_s <= cur_e:
                intervals[i] = [cur_s, max(next_e,cur_e)]
                intervals.pop(i+1)
            else:
                i += 1
        return intervals
