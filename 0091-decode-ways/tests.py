def run(solution):
    solver = solution.Solution()
    assert solver.numDecodings("0") == 0
    assert solver.numDecodings("1") == 1
    assert solver.numDecodings("12") == 2
    assert solver.numDecodings("226") == 3
    assert solver.numDecodings("06") == 0
    assert solver.numDecodings("10") == 1
    assert solver.numDecodings("2101") == 1
    assert solver.numDecodings("100") == 0
    assert solver.numDecodings("27") == 1
    assert solver.numDecodings("11106") == 2
