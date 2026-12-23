def run(solution):
    solver = solution.Solution()
    assert solver.uniquePaths(1, 1) == 1
    assert solver.uniquePaths(3, 7) == 28
    assert solver.uniquePaths(3, 2) == 3
    assert solver.uniquePaths(1, 100) == 1
    assert solver.uniquePaths(100, 1) == 1
    assert solver.uniquePaths(3, 3) == 6
    assert solver.uniquePaths(10, 10) == 48620
