class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range (len(board)):
            rowNums = []
            colNums = []
            squareNums = []

            for j in range (len(board)): 
                rowNums.append(board[i][j])
                colNums.append(board[j][i])

            rowNums = [x for x in rowNums if x != "."]
            colNums = [x for x in colNums if x != "."]

            if len(set(rowNums)) != len(rowNums): 
                return False

            if len(set(colNums)) != len(colNums):
                return False

        for i in range (0, 9, 3): 
            for j in range (0, 9, 3):
                squareSet = [] 
                
                for r in range (i, i+3): 
                    for c in range(j, j+3):
                        if board[r][c] != ".":
                            squareSet.append(board[r][c])
                    
                if len(set(squareSet)) != len(squareSet): 
                    return False


        return True
        
       
            