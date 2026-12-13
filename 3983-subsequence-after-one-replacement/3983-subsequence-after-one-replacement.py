
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        # left[i] = earliest position of s[i] in t
        # when matching s from left to right
        left = [-1] * n

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                break

            left[i] = j
            j += 1

        # Already a subsequence
        if left[-1] != -1:
            return True

        # right[i] = latest position of s[i] in t
        # when matching s from right to left
        right = [m] * n

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        # Try replacing each character in s
        for i in range(n):
            prefix_ok = (i == 0 or left[i - 1] != -1)
            suffix_ok = (i == n - 1 or right[i + 1] != m)

            if not prefix_ok or not suffix_ok:
                continue

            # At least one unused position in t
            before = -1 if i == 0 else left[i - 1]
            after = m if i == n - 1 else right[i + 1]

            if after - before > 1:
                return True

        return False
