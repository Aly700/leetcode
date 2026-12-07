def run(solution):
    solver = solution.Solution()
    assert solver.lengthOfLIS([1]) == 1
    assert solver.lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert solver.lengthOfLIS([0, 1, 0, 3, 2, 3]) == 4
    assert solver.lengthOfLIS([7, 7, 7, 7]) == 1
    assert solver.lengthOfLIS([5, 4, 3, 2, 1]) == 1
    assert solver.lengthOfLIS([-3, -2, -1, 0]) == 4
    assert solver.lengthOfLIS([3, 1, 2, 2, 4]) == 3
