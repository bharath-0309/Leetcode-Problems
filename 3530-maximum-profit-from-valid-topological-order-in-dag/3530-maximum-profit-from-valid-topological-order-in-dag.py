class Solution(object):
    def maxProfit(self, n, edges, score):
        if not edges:
            return sum(s * (i + 1) for i, s in enumerate(sorted(score)))

        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            curr = dp[mask]
            if curr == -1:
                continue
            pos = bin(mask).count('1') + 1
            for i in range(n):
                bit = 1 << i
                if not (mask & bit) and (mask & prereq[i]) == prereq[i]:
                    nxt = mask | bit
                    val = curr + score[i] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[size - 1]