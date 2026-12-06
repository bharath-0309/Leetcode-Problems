class Solution(object):
    def resultGrid(self, image, threshold):
        """
        :type image: List[List[int]]
        :type threshold: int
        :rtype: List[List[int]]
        """
        m, n = len(image), len(image[0])
        region_sum = [[0] * n for _ in range(m)]
        region_count = [[0] * n for _ in range(m)]

        def is_valid_region(r, c):
            for i in range(r, r + 3):
                for j in range(c, c + 3):
                    if j + 1 < c + 3 and abs(image[i][j] - image[i][j + 1]) > threshold:
                        return False
                    if i + 1 < r + 3 and abs(image[i][j] - image[i + 1][j]) > threshold:
                        return False
            return True

        for r in range(m - 2):
            for c in range(n - 2):
                if is_valid_region(r, c):
                    total = 0
                    for i in range(r, r + 3):
                        for j in range(c, c + 3):
                            total += image[i][j]
                    avg = total // 9

                    for i in range(r, r + 3):
                        for j in range(c, c + 3):
                            region_sum[i][j] += avg
                            region_count[i][j] += 1

        result = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if region_count[i][j] > 0:
                    result[i][j] = region_sum[i][j] // region_count[i][j]
                else:
                    result[i][j] = image[i][j]

        return result