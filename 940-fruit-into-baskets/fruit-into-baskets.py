class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        freq_map = dict()
        i, ans = 0, 0

        for j in range(len(fruits)):
            freq_map[fruits[j]] = freq_map.get(fruits[j], 0) + 1

            while len(freq_map) > 2:
                freq_map[fruits[i]] = freq_map[fruits[i]] - 1
                if freq_map[fruits[i]] == 0:
                    freq_map.pop(fruits[i])
                i += 1
            ans = max(ans, j - i + 1)
        return ans