def run(solution):
    solver = solution.Solution()
    assert solver.minDistance("", "") == 0
    assert solver.minDistance("", "abc") == 3
    assert solver.minDistance("abc", "") == 3
    assert solver.minDistance("horse", "ros") == 3
    assert solver.minDistance("intention", "execution") == 5
    assert solver.minDistance("same", "same") == 0
    assert solver.minDistance("ab", "ba") == 2
    assert solver.minDistance("a", "b") == 1
    assert solver.minDistance("kitten", "sitting") == 3
