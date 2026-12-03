def run(solution):
    solver = solution.Solution()
    assert solver.countSubstrings("a") == 1
    assert solver.countSubstrings("abc") == 3
    assert solver.countSubstrings("aaa") == 6
    assert solver.countSubstrings("abba") == 6
    assert solver.countSubstrings("ababa") == 9
    assert solver.countSubstrings("aa") == 3
    assert solver.countSubstrings("a" * 1000) == 500500
