class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        columns = [set() for _ in range(9)]
        rows = [set() for _ in range(9)]
        subboxes = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    continue
                
                num = int(board[i][j])
                row = i
                column = j
                subbox = (i // 3) * 3 + j // 3

                if num in rows[row] or num in columns[column] or num in subboxes[subbox]:
                    return False
                
                rows[row].add(num)
                columns[column].add(num)
                subboxes[subbox].add(num)

        return True