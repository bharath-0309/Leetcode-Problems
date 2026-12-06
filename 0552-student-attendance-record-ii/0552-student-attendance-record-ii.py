class Solution(object):
    def checkRecord(self, n):
        """
        :type n: int
        :rtype: int
        """
        MOD = 10**9 + 7
        # dp[a][l]: number of valid sequences with `a` total 'A's (0 or 1)
        # and `l` consecutive trailing 'L's (0, 1, or 2)
        dp = [[1, 0, 0], [0, 0, 0]]

        for _ in range(n):
            next_dp = [[0, 0, 0], [0, 0, 0]]
            for a in range(2):
                for l in range(3):
                    val = dp[a][l]
                    if val == 0:
                        continue

                    # Append 'P': resets consecutive 'L's to 0
                    next_dp[a][0] = (next_dp[a][0] + val) % MOD

                    # Append 'A': valid only if no 'A' used yet; resets 'L's to 0
                    if a == 0:
                        next_dp[1][0] = (next_dp[1][0] + val) % MOD

                    # Append 'L': valid only if fewer than 2 consecutive 'L's
                    if l < 2:
                        next_dp[a][l + 1] = (next_dp[a][l + 1] + val) % MOD

            dp = next_dp

        return sum(sum(row) for row in dp) % MOD