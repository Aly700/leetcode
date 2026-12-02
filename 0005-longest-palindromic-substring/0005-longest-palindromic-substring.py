class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, length = 0, 1
        for center in range(2 * len(s) - 1):
            left = center // 2
            right = left + center % 2
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > length:
                    start, length = left, right - left + 1
                left -= 1
                right += 1

        return s[start:start + length]
