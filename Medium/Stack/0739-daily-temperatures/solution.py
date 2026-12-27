"""
739. Daily Temperatures  (Medium)
https://leetcode.com/problems/daily-temperatures/

Approach
--------
For each day, find how many days you must wait for a warmer temperature
(0 if there is none).
The brute force scans ahead from every day (O(n^2)). Use a monotonic stack:
- The stack holds INDICES of days still waiting for a warmer day. Their
  temperatures are non-increasing from bottom to top.
- For each day i, while the stack is not empty and temperatures[i] is
  warmer than the day on top (strictly greater):
    pop that day (prev) -> its answer is i - prev
- Then push i, because day i is now waiting for its own warmer day.
- Store indices, not temperatures: we need them for the distance and to
  write the answer in the right place.
- Days still on the stack at the end never found a warmer day: they keep 0.
- Each index is pushed once and popped at most once.

Time:  O(n) - every index enters and leaves the stack at most once
Space: O(n) - the stack (worst case: temperatures never increase)
"""


class Solution:
    def dailyTemperatures(self, temperatures):
        n = len(temperatures)
        ans = [0] * n
        stack = []

        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev = stack.pop()
                ans[prev] = i - prev

            stack.append(i)

        return ans


# --- Solved example --------------------------------------------------------
# Input: temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
#
# i=0 (73): stack empty                    -> push.            stack = [0]
# i=1 (74): 74 > 73 -> pop 0, ans[0] = 1   -> push.            stack = [1]
# i=2 (75): 75 > 74 -> pop 1, ans[1] = 1   -> push.            stack = [2]
# i=3 (71): 71 > 75? no                    -> push.            stack = [2, 3]
# i=4 (69): 69 > 71? no                    -> push.            stack = [2, 3, 4]
# i=5 (72): 72 > 69 -> pop 4, ans[4] = 1
#           72 > 71 -> pop 3, ans[3] = 2
#           72 > 75? no                    -> push.            stack = [2, 5]
# i=6 (76): 76 > 72 -> pop 5, ans[5] = 1
#           76 > 75 -> pop 2, ans[2] = 4   -> push.            stack = [6]
# i=7 (73): 73 > 76? no                    -> push.            stack = [6, 7]
#
# Days 6 and 7 stay on the stack, so ans[6] = ans[7] = 0.
#
# Output: [1, 1, 4, 2, 1, 1, 0, 0]

if __name__ == "__main__":
    s = Solution()
    print(s.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))  # [1, 1, 4, 2, 1, 1, 0, 0]
    print(s.dailyTemperatures([30, 40, 50, 60]))                  # [1, 1, 1, 0]
    print(s.dailyTemperatures([30, 60, 90]))                      # [1, 1, 0]
