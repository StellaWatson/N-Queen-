def dfs_n_queens(n):
    if n<1:
        return []
    cols=set()
    posD=set()
    negD=set()

    result=[]
    board=[-1]*n
    #recursion
    def backtrack(r):
        if r==n:
            # copy=[row for row in board]
            result.append(board.copy())
            return
        for c in range(n):
            if c in cols or (r+c) in posD or (r-c) in negD:
                continue
            cols.add(c)
            posD.add(r+c)
            negD.add(r-c)
            board[r]=c

            backtrack(r + 1)

            cols.remove(c)
            posD.remove(r + c)
            negD.remove(r - c)
            board[r] = -1

    backtrack(0)
    return result
print(dfs_n_queens(5))
