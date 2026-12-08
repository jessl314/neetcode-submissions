class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        up_rows = set()
        up_cols = set()
        # find the rows and cols of all 0s 
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    up_rows.add(i)
                    up_cols.add(j)
        # for every time we encounter a row/col that matches the ones with 0s
        # update
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if i in up_rows or j in up_cols:
                    matrix[i][j] = 0
        