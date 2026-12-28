def run(solution):
    solver = solution.Solution()
    assert solver.findTargetSumWays([0], 0) == 2
    assert solver.findTargetSumWays([1], 1) == 1
    assert solver.findTargetSumWays([1], -1) == 1
    assert solver.findTargetSumWays([1, 1, 1, 1, 1], 3) == 5
    assert solver.findTargetSumWays([0, 0, 1], 1) == 4
    assert solver.findTargetSumWays([1, 2], 0) == 0
    assert solver.findTargetSumWays([1, 2], 4) == 0
    assert solver.findTargetSumWays([2, 3, 5], -10) == 1
    assert solver.findTargetSumWays([0] * 20, 0) == 1048576
