class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0

        for word in words:
            if len(word) <= len(s) - idx:
                for w in word:
                    if w == s[idx]:
                        idx += 1
                    else:
                        return False
            else:
                return False

            if idx == len(s):
                return True
        return False