class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def best_between(start, end):
            two_back = one_back = 0
            for i in range(start, end):
                two_back, one_back = one_back, max(one_back, two_back + nums[i])
            return one_back

        return max(best_between(0, len(nums) - 1), best_between(1, len(nums)))
