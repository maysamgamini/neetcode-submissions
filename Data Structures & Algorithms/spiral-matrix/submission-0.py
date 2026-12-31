class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix:
            return []
        def getdirection(i:int):
            directions = [(0,1),(1,0),(0,-1),(-1,0)]
            return directions[i%4]
        seen = set()
        rows= len(matrix)
        cols = len(matrix[0])
        result = []
        i = 0
        new_r = 0
        new_c = -1 
        while len(seen) < rows * cols:
            dr, dc = getdirection(i)
            new_r, new_c = new_r + dr, new_c + dc
            if (new_r, new_c) not in seen and new_r < rows and new_r >= 0 and new_c < cols and new_c >= 0:
                result.append(matrix[new_r][new_c])
            else:
                i += 1
                new_r -= dr
                new_c -= dc
            seen.add((new_r,new_c))
            print(f'seen:{seen}-result:{result}-direction{dr},{dc}-new_r{new_r}-new_c{new_c}')
        return result
                
        