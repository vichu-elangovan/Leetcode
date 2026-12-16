"""
56. Merge Intervals  (Medium)
https://leetcode.com/problems/merge-intervals/

Approach
--------
Merge all overlapping intervals and return the non-overlapping result.
- Sort the intervals by start time. After sorting, any interval that
  overlaps the current group must come right after it.
- Keep a list `merged`. For each interval:
    if merged is non-empty and interval starts at or before the end of
    the last merged interval (interval[0] <= merged[-1][1]), they overlap:
    extend the end with max(old end, new end). The max handles an interval
    fully inside the previous one.
    otherwise there is a gap: append it as a new interval.
- <= means intervals that only touch ([1,4] and [4,5]) are merged.

Time:  O(n log n) - sorting dominates, the pass is O(n)
Space: O(n) - the merged list (plus the sort)
"""


class Solution(object):
    def merge(self, intervals):
        intervals.sort()

        merged = []

        for interval in intervals:
            if merged and interval[0] <= merged[-1][1]:
                merged[-1][1] = max(
                    merged[-1][1],
                    interval[1]
                )
            else:
                merged.append(interval)

        return merged


# --- Solved example --------------------------------------------------------
# Input: intervals = [[1, 3], [8, 10], [2, 6], [15, 18]]
# Sorted: [[1, 3], [2, 6], [8, 10], [15, 18]]
#
# [1, 3]:   merged empty         -> append.            merged = [[1, 3]]
# [2, 6]:   2 <= 3 (overlap)     -> end = max(3, 6).   merged = [[1, 6]]
# [8, 10]:  8 <= 6? no (gap)     -> append.            merged = [[1, 6], [8, 10]]
# [15, 18]: 15 <= 10? no (gap)   -> append.            merged = [[1, 6], [8, 10], [15, 18]]
#
# Output: [[1, 6], [8, 10], [15, 18]]

if __name__ == "__main__":
    s = Solution()
    print(s.merge([[1, 3], [2, 6], [8, 10], [15, 18]]))  # [[1, 6], [8, 10], [15, 18]]
    print(s.merge([[1, 4], [4, 5]]))                     # [[1, 5]]
    print(s.merge([[1, 10], [2, 3]]))                    # [[1, 10]]
