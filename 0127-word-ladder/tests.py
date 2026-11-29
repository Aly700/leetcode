def run(solution):
    solver = solution.Solution()
    assert solver.ladderLength("a", "b", ["b"]) == 2
    assert solver.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5
    assert solver.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
    assert solver.ladderLength("hit", "cog", ["cog"]) == 0
    assert solver.ladderLength("ab", "cd", ["ab", "ad", "cd", "cb"]) == 3
    assert solver.ladderLength("aaa", "bbb", ["aab", "abb", "bbb", "aba", "baa"]) == 4
    assert solver.ladderLength("hot", "dog", ["hot", "dog", "dot"]) == 3
