class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # get the rows and columns with 0s in set
        # iterate through the matrix and set to 0 if row or column is in set

        zeroR = set()
        zeroC = set()

        rows = len(matrix)
        cols = len(matrix[0])

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    zeroR.add(r)
                    zeroC.add(c)
        
        for r in range(rows):
            for c in range(cols):
                if r in zeroR or c in zeroC:
                    matrix[r][c] = 0

        
        