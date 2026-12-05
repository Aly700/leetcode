def run(solution):
    solver = solution.Solution()
    assert solver.maxProduct([0]) == 0
    assert solver.maxProduct([-2]) == -2
    assert solver.maxProduct([2, 3, -2, 4]) == 6
    assert solver.maxProduct([-2, 0, -1]) == 0
    assert solver.maxProduct([-2, 3, -4]) == 24
    assert solver.maxProduct([-2, -3, -4]) == 12
    assert solver.maxProduct([0, -2, -3, 0, -4]) == 6
    assert solver.maxProduct([-1, -1, -1, -1]) == 1
