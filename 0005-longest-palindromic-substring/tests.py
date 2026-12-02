def valid(solver, s, length):
    result = solver.longestPalindrome(s)
    return result in s and result == result[::-1] and len(result) == length


def run(solution):
    solver = solution.Solution()
    assert valid(solver, "a", 1)
    assert valid(solver, "babad", 3)
    assert valid(solver, "cbbd", 2)
    assert valid(solver, "ac", 1)
    assert valid(solver, "aaaa", 4)
    assert valid(solver, "forgeeksskeegfor", 10)
    assert valid(solver, "abacdfgdcaba", 3)
