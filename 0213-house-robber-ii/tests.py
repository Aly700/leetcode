def run(solution):
    solver = solution.Solution()
    assert solver.rob([0]) == 0
    assert solver.rob([7]) == 7
    assert solver.rob([2, 3]) == 3
    assert solver.rob([2, 3, 2]) == 3
    assert solver.rob([1, 2, 3, 1]) == 4
    assert solver.rob([5, 1, 1, 5]) == 6
    assert solver.rob([2, 7, 9, 3, 1]) == 11
    assert solver.rob([0, 0, 0]) == 0
