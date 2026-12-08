"""
974. Subarray Sums Divisible by K  (Medium)
https://leetcode.com/problems/subarray-sums-divisible-by-k/

Approach
--------
A subarray (j+1 .. i) is divisible by k exactly when
(prefix[i] - prefix[j]) % k == 0, i.e. prefix[i] % k == prefix[j] % k.
- Keep a running prefix_sum and take remainder = prefix_sum % k.
- Every earlier prefix with the same remainder gives one valid subarray
  ending here, so add frequency[remainder] to the answer.
- Then record this remainder (lookup BEFORE update).
- Start with {0: 1}: the empty prefix has remainder 0, so subarrays
  starting at index 0 are counted.
- In Python, % with a positive k never returns a negative value, so
  negative numbers need no special handling.

Time:  O(n) - one pass, O(1) average per dictionary operation
Space: O(k) - at most k different remainders
"""


class Solution:
    def subarraysDivByK(self, nums, k):
        frequency = {0: 1}
        prefix_sum = 0
        count = 0

        for num in nums:
            prefix_sum += num
            remainder = prefix_sum % k

            if remainder in frequency:
                count += frequency[remainder]
            else:
                frequency[remainder] = 0

            frequency[remainder] += 1

        return count


# --- Solved example --------------------------------------------------------
# Input: nums = [4, 5, 0, -2, -3, 1], k = 5
# frequency = {0: 1}, prefix_sum = 0, count = 0
#
# num=4:  sum=4, rem=4. Not seen.        count=0, freq={0:1, 4:1}
# num=5:  sum=9, rem=4. Seen 1 time.     count=1, freq={0:1, 4:2}
# num=0:  sum=9, rem=4. Seen 2 times.    count=3, freq={0:1, 4:3}
# num=-2: sum=7, rem=2. Not seen.        count=3, freq={0:1, 4:3, 2:1}
# num=-3: sum=4, rem=4. Seen 3 times.    count=6, freq={0:1, 4:4, 2:1}
# num=1:  sum=5, rem=0. Seen 1 time.     count=7, freq={0:2, 4:4, 2:1}
#
# Output: 7

if __name__ == "__main__":
    s = Solution()
    print(s.subarraysDivByK([4, 5, 0, -2, -3, 1], 5))  # 7
    print(s.subarraysDivByK([5], 9))                   # 0
    print(s.subarraysDivByK([-1, 2, 9], 2))            # 2
