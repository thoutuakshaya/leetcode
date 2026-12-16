
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Longest non-decreasing subarray ending at i
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Longest non-decreasing subarray starting at i
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Replace one element just outside an existing run
        ans = min(n, max(left) + 1)

        # Try replacing nums[i] to connect left and right
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans
