class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        
        for i in range (9): 
            rowNums = []
            colNums = []
            for j in range (9):
                rowNums.append(board[i][j])
                colNums.append(board[j][i])

            rowNums = [x for x in rowNums if x != "."]
            colNums = [x for x in colNums if x != "."]

            if len(set(rowNums)) != len(rowNums):
                return False

            if len (set(colNums)) != len(colNums):
                return False
    
        for i in range (0, 9, 3):
            for j in range (0, 9, 3): 
                squareNums = []
                for r in range (i, i+3): 
                    for c in range (j, j+3): 
                        squareNums.append(board[r][c])
                
                squareNums = [x for x in squareNums if x != "."]

                if len(set(squareNums)) != len(squareNums): 
                    return False

        return True