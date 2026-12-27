def run(solution):
    solver = solution.Solution()
    assert solver.change(0, [1]) == 1
    assert solver.change(5, [1, 2, 5]) == 4
    assert solver.change(3, [2]) == 0
    assert solver.change(10, [10]) == 1
    assert solver.change(4, [1, 2]) == 3
    assert solver.change(6, [2, 3]) == 2
    assert solver.change(5, [5, 2, 1]) == 4
    assert solver.change(1, [2, 3]) == 0
