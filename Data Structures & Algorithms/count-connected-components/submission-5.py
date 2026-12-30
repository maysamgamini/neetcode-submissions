from typing import List

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # Path halving (iterative compression)
                x = parent[x]
            return x

        def union(x: int, y: int) -> int:
            root_x, root_y = find(x), find(y)
            if root_x == root_y:
                return 0  # Already in the same component

            # Attach the smaller tree under the larger tree
            if size[root_x] < size[root_y]:
                root_x, root_y = root_y, root_x

            parent[root_y] = root_x
            size[root_x] += size[root_y]
            return 1  # Merged two distinct components

        components = n
        for u, v in edges:
            components -= union(u, v)

        return components