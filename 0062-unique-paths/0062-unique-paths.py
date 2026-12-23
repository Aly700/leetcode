class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if n > m:
            m, n = n, m
        paths = [1] * n
        for _ in range(1, m):
            for col in range(1, n):
                paths[col] += paths[col - 1]

        return paths[-1]
