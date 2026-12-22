class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board[i])):
                val = board[i][j]

                if val == ".":
                    continue

                if val not in rows[i]:
                    rows[i].add(val)
                else:
                    return False

                if val not in cols[j]:
                    cols[j].add(val)
                else:
                    return False

                if val not in boxes[(i // 3, j // 3)]:
                    boxes[(i // 3, j // 3)].add(val)
                else:
                    return False

        return True
        
        