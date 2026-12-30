class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [i for i in range(n)]
        size = [1] * n
        def find(x:int):
            while graph[x] != x:
                graph[x] = graph[graph[x]]
                x = graph[x]
            return x
        
        def union(x:int, y:int):
            root_x, root_y = find(x), find(y)
            if root_x == root_y:
                return 0
            
            if size[root_x] < size[root_y]:
                root_x, root_y = root_y, root_x
            
            graph[root_y] = root_x
            size[root_x] += size[root_y]

            return 1

        component = n
        for u,v in edges:
            component -= union(u,v)
        
        return component
        