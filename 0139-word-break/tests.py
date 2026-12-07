def run(solution):
    solver = solution.Solution()
    assert solver.wordBreak("a", ["a"]) is True
    assert solver.wordBreak("a", ["b"]) is False
    assert solver.wordBreak("leetcode", ["leet", "code"]) is True
    assert solver.wordBreak("applepenapple", ["apple", "pen"]) is True
    assert solver.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    assert solver.wordBreak("aaaaaaa", ["aaaa", "aaa"]) is True
    assert solver.wordBreak("cars", ["car", "ca", "rs"]) is True
    assert solver.wordBreak("a" * 299 + "b", ["a", "aa", "aaa", "aaaa"]) is False
