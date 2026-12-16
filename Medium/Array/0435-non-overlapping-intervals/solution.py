"""
435. Non-overlapping Intervals  (Medium)
https://leetcode.com/problems/non-overlapping-intervals/

Approach
--------
Find the minimum number of intervals to remove so the rest do not overlap.
Same as: keep as many intervals as possible, and count the rest.
- Sort by END time. Keeping the interval that finishes earliest leaves
  the most room for the following ones (greedy choice).
- Keep the first interval and remember its end as prev_end.
- For each next interval:
    if it starts before prev_end, it overlaps: remove it (count += 1).
    It ends later than the one we kept, so it is the worse one to keep.
    otherwise there is no overlap: keep it and set prev_end to its end.
- Use < (not <=): intervals that only touch ([1,2] and [2,3]) do not overlap.

Time:  O(n log n) - sorting dominates, the pass is O(n)
Space: O(1) extra - besides the sort
"""


class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        if not intervals:
            return 0

        intervals.sort(key=lambda x: x[1])

        remove = 0
        prev_end = intervals[0][1]

        for i in range(1, len(intervals)):
            if intervals[i][0] < prev_end:
                remove += 1
            else:
                prev_end = intervals[i][1]

        return remove


# --- Solved example --------------------------------------------------------
# Input: intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]
# Sorted by end: [[1, 2], [2, 3], [1, 3], [3, 4]]
# prev_end = 2, remove = 0
#
# [2, 3]: 2 < 2? no  -> keep, prev_end = 3
# [1, 3]: 1 < 3? yes -> overlap, remove = 1
# [3, 4]: 3 < 3? no  -> keep, prev_end = 4
#
# Output: 1   (remove [1, 3])

if __name__ == "__main__":
    s = Solution()
    print(s.eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]))  # 1
    print(s.eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]))          # 2
    print(s.eraseOverlapIntervals([[1, 2], [2, 3]]))                  # 0
