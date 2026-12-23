def run(solution):
    solver = solution.Solution()
    assert solver.minPathSum([[0]]) == 0
    assert solver.minPathSum([[5]]) == 5
    assert solver.minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert solver.minPathSum([[1, 2, 3], [4, 5, 6]]) == 12
    assert solver.minPathSum([[1, 2, 3]]) == 6
    assert solver.minPathSum([[1], [2], [3]]) == 6
    assert solver.minPathSum([[1, 2, 100], [3, 100, 1], [1, 1, 1]]) == 7
    assert solver.minPathSum([[0, 0], [0, 0]]) == 0
