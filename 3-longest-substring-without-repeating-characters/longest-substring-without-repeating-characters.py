class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq_map = dict()
        i, j = 0, 0
        ans = 0
        for c in s:
            while c in freq_map:
                freq_map.pop(s[i])
                i += 1
            freq_map[c] = 1
            j += 1
            ans = max(ans, j - i)
            
        return ans