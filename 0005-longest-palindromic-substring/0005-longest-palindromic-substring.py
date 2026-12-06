class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        if not s:
            return ""

        start, end = 0, 0

        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # Return the length of the valid palindrome found
            return right - left - 1

        for i in range(len(s)):
            len1 = expand(i, i)       # Odd-length palindrome
            len2 = expand(i, i + 1)   # Even-length palindrome
            max_len = max(len1, len2)

            if max_len > end - start + 1:
                start = i - (max_len - 1) // 2
                end = i + max_len // 2

        return s[start : end + 1]