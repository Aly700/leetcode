def run(solution):
    solver = solution.Solution()
    assert solver.rob([0]) == 0
    assert solver.rob([7]) == 7
    assert solver.rob([1, 2, 3, 1]) == 4
    assert solver.rob([2, 7, 9, 3, 1]) == 12
    assert solver.rob([2, 1, 1, 2]) == 4
    assert solver.rob([9, 1]) == 9
    assert solver.rob([0, 0, 0]) == 0
