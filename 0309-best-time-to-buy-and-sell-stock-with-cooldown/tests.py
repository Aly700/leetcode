def run(solution):
    solver = solution.Solution()
    assert solver.maxProfit([0]) == 0
    assert solver.maxProfit([1]) == 0
    assert solver.maxProfit([1, 2, 3, 0, 2]) == 3
    assert solver.maxProfit([5, 4, 3, 2]) == 0
    assert solver.maxProfit([1, 2, 4]) == 3
    assert solver.maxProfit([2, 1, 4]) == 3
    assert solver.maxProfit([1, 2, 0, 2]) == 2
    assert solver.maxProfit([6, 1, 3, 2, 4, 7]) == 6
