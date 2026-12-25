def run(solution):
    solver = solution.Solution()
    assert solver.longestCommonSubsequence("a", "a") == 1
    assert solver.longestCommonSubsequence("a", "b") == 0
    assert solver.longestCommonSubsequence("abcde", "ace") == 3
    assert solver.longestCommonSubsequence("abc", "abc") == 3
    assert solver.longestCommonSubsequence("abc", "def") == 0
    assert solver.longestCommonSubsequence("aaaa", "aa") == 2
    assert solver.longestCommonSubsequence("abcbdab", "bdcaba") == 4
    assert solver.longestCommonSubsequence("ba", "ab") == 1
