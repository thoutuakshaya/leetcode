class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        import math

        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(ab, c)

        low = 1
        high = min(a, b, c) * n

        while low < high:
            mid = (low + high) // 2

            count = (mid // a + mid // b + mid // c
                     - mid // ab - mid // bc - mid // ac
                     + mid // abc)

            if count < n:
                low = mid + 1
            else:
                high = mid

        return low