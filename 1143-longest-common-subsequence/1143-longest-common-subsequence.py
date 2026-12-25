class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text2) > len(text1):
            text1, text2 = text2, text1
        previous = [0] * (len(text2) + 1)
        for a in text1:
            current = [0]
            for j, b in enumerate(text2, 1):
                if a == b:
                    current.append(previous[j - 1] + 1)
                else:
                    current.append(max(previous[j], current[-1]))
            previous = current

        return previous[-1]
