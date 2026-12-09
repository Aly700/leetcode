class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False

        target = total // 2
        possible = [True] + [False] * target
        for value in nums:
            for subtotal in range(target, value - 1, -1):
                possible[subtotal] = possible[subtotal] or possible[subtotal - value]
            if possible[target]:
                return True

        return False
