"""
1524. Number of Sub-arrays With Odd Sum  (Medium)
https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/

Approach
--------
A subarray (j+1 .. i) has an odd sum exactly when prefix[i] and prefix[j]
have DIFFERENT parity (odd - even or even - odd is odd).
- Keep counts of earlier prefixes: `even` (starts at 1 for the empty
  prefix, sum 0) and `odd` (starts at 0).
- Running prefix_sum. If it is even, every earlier odd prefix makes a
  valid subarray ending here: count += odd. If it is odd, every earlier
  even prefix does: count += even.
- Then record the current prefix's parity (lookup BEFORE update).
- Return count % (10^9 + 7). Python ints never overflow, so taking the
  mod once at the end is fine (in Java, take it inside the loop).

Time:  O(n) - one pass
Space: O(1) - two counters
"""


class Solution:
    def numOfSubarrays(self, arr):
        odd = 0
        even = 1
        prefix_sum = 0
        count = 0
        mod = 10**9 + 7

        for num in arr:
            prefix_sum += num

            if prefix_sum % 2 == 0:
                count += odd
                even += 1
            else:
                count += even
                odd += 1

        return count % mod


# --- Solved example --------------------------------------------------------
# Input: arr = [1, 3, 5]
# even = 1, odd = 0, prefix_sum = 0, count = 0
#
# num=1: sum=1 (odd).  count += even(1) -> 1,  odd=1
# num=3: sum=4 (even). count += odd(1)  -> 2,  even=2
# num=5: sum=9 (odd).  count += even(2) -> 4,  odd=2
#
# Output: 4   (subarrays [1], [1,3,5], [3,5]... check: [1], [5], [1,3,5], [3,5]? 
#              [3,5]=8 is even, so the four are [1], [3], [5], [1,3,5])

if __name__ == "__main__":
    s = Solution()
    print(s.numOfSubarrays([1, 3, 5]))  # 4
    print(s.numOfSubarrays([2, 4, 6]))  # 0
    print(s.numOfSubarrays([1, 2, 3, 4, 5, 6, 7]))  # 16
