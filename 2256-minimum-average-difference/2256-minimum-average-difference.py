class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0

        mini = float('inf')
        ans = 0

        for i in range(n):
            prefix += nums[i]

            left_avg = prefix // (i + 1)

            right_sum = total - prefix

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = right_sum // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < mini:
                mini = diff
                ans = i

        return ans