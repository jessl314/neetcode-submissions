class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rowZ = False
        # find the rows and cols of all 0s 
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    if i > 0: 
                        matrix[i][0] = 0
                    else:
                        rowZ = True
                    
        # for every time we encounter a row/col that matches the ones with 0s
        # update
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0
        
        if matrix[0][0] == 0:
            for r in range(len(matrix)):
                matrix[r][0] = 0
        
        if rowZ:
            for c in range(len(matrix[0])):
                matrix[0][c] = 0

        