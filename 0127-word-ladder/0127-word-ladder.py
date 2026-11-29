class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        remaining = set(wordList)
        if endWord not in remaining:
            return 0

        front, back = {beginWord}, {endWord}
        remaining.discard(beginWord)
        remaining.remove(endWord)
        length = 1
        while front and back:
            if len(front) > len(back):
                front, back = back, front
            next_front = set()
            for word in front:
                for i in range(len(word)):
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if ch == word[i]:
                            continue
                        candidate = word[:i] + ch + word[i + 1:]
                        if candidate in back:
                            return length + 1
                        if candidate in remaining:
                            remaining.remove(candidate)
                            next_front.add(candidate)
            front = next_front
            length += 1

        return 0
