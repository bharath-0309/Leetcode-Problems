class Solution(object):
    def palindromePairs(self, words):
        word_to_idx = {word: i for i, word in enumerate(words)}
        res = []

        for i, word in enumerate(words):
            n = len(word)
            for j in range(n + 1):
                prefix = word[:j]
                suffix = word[j:]

                if prefix == prefix[::-1]:
                    rev_suffix = suffix[::-1]
                    if rev_suffix in word_to_idx and word_to_idx[rev_suffix] != i:
                        res.append([word_to_idx[rev_suffix], i])

                if j < n and suffix == suffix[::-1]:
                    rev_prefix = prefix[::-1]
                    if rev_prefix in word_to_idx and word_to_idx[rev_prefix] != i:
                        res.append([i, word_to_idx[rev_prefix]])

        return res