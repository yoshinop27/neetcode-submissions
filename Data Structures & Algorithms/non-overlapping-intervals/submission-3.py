class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # sort the intervals -> 
            # dont remove candidates that have no overlap
                # remove candidates with overlap
                    # link interval -> connects to multiple intervals (remove link intervals)
        intervals.sort()
        start = len(intervals)
        # return the amount of intervals removed
        i = 0
        prev_e = -float('inf')
        removed = 0
        while i < len(intervals):
            cur_s, cur_e = intervals[i]
            if cur_s >= prev_e: 
                prev_e = cur_e
            else:
                removed += 1
                prev_e = min(prev_e, cur_e)
            i += 1
        return removed

                
  
