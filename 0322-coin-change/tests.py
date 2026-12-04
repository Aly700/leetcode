def run(solution):
    solver = solution.Solution()
    assert solver.coinChange([1], 0) == 0
    assert solver.coinChange([1, 2, 5], 11) == 3
    assert solver.coinChange([2], 3) == -1
    assert solver.coinChange([1], 1) == 1
    assert solver.coinChange([1, 3, 4], 6) == 2
    assert solver.coinChange([2, 5], 10) == 2
    assert solver.coinChange([2, 4], 7) == -1
    assert solver.coinChange([186, 419, 83, 408], 6249) == 20
