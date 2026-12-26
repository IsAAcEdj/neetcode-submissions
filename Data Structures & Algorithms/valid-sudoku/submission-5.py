class Solution:
    from collections import defaultdict
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        for i in range(rows):
            dic = defaultdict(int)
            dic1 = defaultdict(int)
            for j in range(rows):
                dic[board[i][j]] += 1
                if dic[board[i][j]] >= 2 and board[i][j] != ".":
                    print(dic[board[i][j]])
                    return False
                dic1[board[j][i]] += 1
                if dic1[board[j][i]] >= 2 and board[j][i] != ".":
                    print(dic[board[j][i]])
                    return False
        for i in range(3):
            for j in range(3):
                dic = defaultdict(int)
                for k in range(3):
                    for l in range(3):
                        dic[board[k + (i * 3)][l + (j * 3)]] += 1
                        if dic[board[k + (i * 3)][l + (j * 3)]] >= 2 and board[k + (i * 3)][l + (j * 3)] != ".":
                            print(dic[board[k * i][l * j]])
                            return False
        return True