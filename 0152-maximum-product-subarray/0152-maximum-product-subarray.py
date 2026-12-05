class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        smallest = largest = answer = nums[0]
        for i in range(1, len(nums)):
            value = nums[i]
            if value < 0:
                smallest, largest = largest, smallest
            largest = max(value, largest * value)
            smallest = min(value, smallest * value)
            answer = max(answer, largest)

        return answer
