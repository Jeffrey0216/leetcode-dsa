class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def gcd(x,y):
            while y:
                x,y = y,x%y
            return x
        def lcm(x,y):
            return (x*y) // gcd(x,y)
        lcm_ab = lcm(a,b)
        lcm_ac = lcm(a,c)
        lcm_bc = lcm(b,c)
        lcm_abc = lcm(lcm_ab,c)
        def count(x):
            return (
                x // a
                + x // b
                + x // c
                - x // lcm_ab
                - x // lcm_ac
                - x // lcm_bc
                + x // lcm_abc
            )
        low = 1
        high = min(a, b, c) * n

        while low < high:
            mid = (low + high) // 2

            if count(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low
        