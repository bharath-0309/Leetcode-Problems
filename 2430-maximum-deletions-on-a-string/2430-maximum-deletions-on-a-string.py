class Solution(object):
    def deleteString(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        if len(set(s)) == 1:
            return n
        lcp = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(n - 1, i, -1):
                if s[i] == s[j]:
                    lcp[i][j] = 1 + lcp[i + 1][j + 1]

        dp = [1] * n
        for i in range(n - 2, -1, -1):
            max_len = (n - i) // 2
            for k in range(1, max_len + 1):
                if lcp[i][i + k] >= k:
                    if 1 + dp[i + k] > dp[i]:
                        dp[i] = 1 + dp[i + k]

        return dp[0]