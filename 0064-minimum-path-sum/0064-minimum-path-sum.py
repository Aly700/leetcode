class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        cols = len(grid[0])
        cost = [0] + [float("inf")] * (cols - 1)
        for row in grid:
            for col, value in enumerate(row):
                left = cost[col - 1] if col else float("inf")
                cost[col] = value + min(cost[col], left)

        return cost[-1]
