def run(solution):
    solver = solution.Solution()
    assert solver.canPartition([1]) is False
    assert solver.canPartition([1, 1]) is True
    assert solver.canPartition([1, 5, 11, 5]) is True
    assert solver.canPartition([1, 2, 3, 5]) is False
    assert solver.canPartition([1, 2, 5]) is False
    assert solver.canPartition([2, 2, 3, 5]) is False
    assert solver.canPartition([3, 3, 3, 3]) is True
    assert solver.canPartition([100] * 200) is True
