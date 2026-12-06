class Solution(object):
    def expressiveWords(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: int
        """
        def is_stretchy(word):
            i, j = 0, 0
            n, m = len(s), len(word)

            while i < n and j < m:
                if s[i] != word[j]:
                    return False

                start_i = i
                while i < n and s[i] == s[start_i]:
                    i += 1
                len_s = i - start_i

                start_j = j
                while j < m and word[j] == word[start_j]:
                    j += 1
                len_w = j - start_j

                if len_s < len_w or (len_s != len_w and len_s < 3):
                    return False

            return i == n and j == m

        return sum(1 for word in words if is_stretchy(word))