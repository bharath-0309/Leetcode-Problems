from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        adj = defaultdict(list)
        degree_diff = defaultdict(int)  # out_degree - in_degree

        for u, v in pairs:
            adj[u].append(v)
            degree_diff[u] += 1
            degree_diff[v] -= 1

        # Determine the starting node of the Eulerian path
        start_node = pairs[0][0]
        for node, diff in degree_diff.items():
            if diff == 1:
                start_node = node
                break

        # Iterative Hierholzer's algorithm to avoid recursion depth limits
        path = []
        stack = [start_node]

        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        # Reverse the vertex path and form consecutive [start, end] pairs
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]