class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        row0_zeros = any(matrix[0][j] == 0 for j in range(cols))
        col0_zeros = any(matrix[i][0] == 0 for i in range(rows))

        for i in range(1, rows):
            for j in range(1, cols):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    matrix[i][0] = 0
        
        for i in range(1, rows):
            for j in range(1, cols):
                if not matrix[0][j] or not matrix[i][0]:
                    matrix[i][j] = 0

        if row0_zeros:
            for j in range(cols):
                matrix[0][j] = 0

        if col0_zeros:
            for i in range(rows):
                matrix[i][0] = 0        
        
        