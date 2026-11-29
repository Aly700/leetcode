class Solution:
    def rob(self, nums: List[int]) -> int:
        previous = 0
        best = 0
        for money in nums:
            previous, best = best, max(best, previous + money)

        return best
