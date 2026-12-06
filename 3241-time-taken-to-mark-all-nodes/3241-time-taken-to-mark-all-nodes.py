class Solution(object):
    def timeTaken(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        n = len(edges) + 1
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        # Build parent array and BFS/DFS traversal order rooted at 0
        parent = [-1] * n
        order = [0]
        for u in order:
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)

        # Pass 1 (Bottom-Up): Track top 2 subtree distances for each node
        max1 = [0] * n
        max2 = [0] * n
        best_child = [-1] * n

        for u in reversed(order):
            p = parent[u]
            if p != -1:
                w = 1 if (u & 1) else 2
                dist = max1[u] + w
                if dist > max1[p]:
                    max2[p] = max1[p]
                    max1[p] = dist
                    best_child[p] = u
                elif dist > max2[p]:
                    max2[p] = dist

        # Pass 2 (Top-Down Rerooting): Propagate upward distances to children
        ans = [0] * n
        up_dist = [0] * n

        for u in order:
            ans[u] = max(max1[u], up_dist[u])
            w_to_u = 1 if (u & 1) else 2
            for v in adj[u]:
                if v != parent[u]:
                    best_other = max2[u] if v == best_child[u] else max1[u]
                    up_dist[v] = max(up_dist[u], best_other) + w_to_u

        return ans