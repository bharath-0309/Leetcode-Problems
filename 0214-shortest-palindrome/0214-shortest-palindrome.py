class Solution(object):
    def shortestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        if not s:
            return ""

        rev_s = s[::-1]
        combined = s + "#" + rev_s
        lps = [0] * len(combined)

        j = 0
        for i in range(1, len(combined)):
            while j > 0 and combined[i] != combined[j]:
                j = lps[j - 1]
            if combined[i] == combined[j]:
                j += 1
            lps[i] = j

        longest_pal_prefix_len = lps[-1]
        return rev_s[: len(s) - longest_pal_prefix_len] + s