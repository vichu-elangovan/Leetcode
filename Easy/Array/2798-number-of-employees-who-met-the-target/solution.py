"""
2798. Number of Employees Who Met the Target  (Easy)
https://leetcode.com/problems/number-of-employees-who-met-the-target/

Approach
--------
Count the employees who worked at least `target` hours.
- Go through hours once, and add 1 to count for every value >= target.
- Use >= (not >): working exactly the target hours also meets it.
- One-liner: sum(h >= target for h in hours), since True counts as 1.

Time:  O(n) - one pass
Space: O(1) - a single counter
"""


class Solution(object):
    def numberOfEmployeesWhoMetTarget(self, hours, target):
        count = 0

        for hour in hours:
            if hour >= target:
                count += 1

        return count


# --- Solved example --------------------------------------------------------
# Input: hours = [0, 1, 2, 3, 4], target = 2
#
# 0 >= 2? no.  count = 0
# 1 >= 2? no.  count = 0
# 2 >= 2? yes. count = 1   (exactly the target still counts)
# 3 >= 2? yes. count = 2
# 4 >= 2? yes. count = 3
#
# Output: 3

if __name__ == "__main__":
    s = Solution()
    print(s.numberOfEmployeesWhoMetTarget([0, 1, 2, 3, 4], 2))   # 3
    print(s.numberOfEmployeesWhoMetTarget([5, 1, 4, 2, 2], 6))   # 0
    print(s.numberOfEmployeesWhoMetTarget([7, 7, 7], 7))         # 3
