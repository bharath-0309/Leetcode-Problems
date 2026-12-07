class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        s = list(hamsters)
        n = len(s)
        buckets = 0

        for i in range(n):
            if s[i] == 'H':
                # Already fed by a bucket to its left
                if i > 0 and s[i - 1] == 'B':
                    continue
                # Greedily place a bucket to its right so it can also feed i + 2
                if i + 1 < n and s[i + 1] == '.':
                    s[i + 1] = 'B'
                    buckets += 1
                # Otherwise, place a bucket to its left
                elif i > 0 and s[i - 1] == '.':
                    s[i - 1] = 'B'
                    buckets += 1
                # No adjacent empty spot available
                else:
                    return -1

        return buckets