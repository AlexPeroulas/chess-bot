board = [
['r','n','b','q','k','b','n','r'],#0
['p','p','p','p','p','p','p','p'],#1
['.','.','.','.','.','.','.','.'],#2
['.','.','.','.','.','.','.','.'],#3
['.','.','.','.','.','.','.','.'],#4
['.','.','.','.','.','.','.','.'],#5
['P','P','P','P','P','P','P','P'],#6
['R','N','B','Q','K','B','N','R'] #7
]#0  #1  #2  #3  #4  #5  #6  #7

blackPieces = ['r','n','b','q','k','p']
whitePieces = ['R','N','B','Q','K','P']

rowMax = len(board)
collumnMax = len(board[0])



def addVertical(row, collumn):
    moves = []
    for i in range(row + 1, rowMax):
        moves.append((i, collumn))
    for i in range(0, row):
        moves.append((i, collumn))
    return moves
    
def addHorizontal(row, collumn):
    moves = []
    for i in range(collumn + 1, collumnMax):
        moves.append((row, i))
    for i in range(0, collumn):
        moves.append((row, i))
    return moves

def addDiagonal(row, collumn):
    moves = []
    #down right
    i = 1
    while row + i < rowMax and collumn + i < collumnMax:
        moves.append((row + i, collumn + i))
        i += 1
    #down left
    i = 1
    while row + i < rowMax and collumn - i >= 0:
        moves.append((row + i, collumn - i))
        i += 1
    #up right
    i = 1
    while row - i >= 0 and collumn + i < collumnMax:
        moves.append((row - i, collumn + i))
        i += 1
    #up left
    i = 1
    while row - i >= 0 and collumn - i >= 0:
        moves.append((row - i, collumn - i))
        i += 1

    return moves

#doesnt check if theres another piece there
def BaseLegalMoves(row, collumn):
    moves = []

    
    
    #black pawn moves
    if board[row][collumn] == 'p':
        if row == 1:
            moves.append((row+1, collumn))
            if collumn + 1 < collumnMax:
                moves.append((row+1, collumn + 1))
            if collumn - 1 >= 0:
                moves.append((row+1, collumn - 1))
            moves.append((row+2, collumn))
        elif row < rowMax - 1:
            moves.append((row+1, collumn))
            if collumn + 1 < collumnMax:
                moves.append((row+1, collumn + 1))
            if collumn - 1 >= 0:
                moves.append((row+1, collumn - 1))    
    #white pawn moves
    if board[row][collumn] == 'P':
        if row == 6:
            moves.append((row-1, collumn))
            if(collumn + 1 < collumnMax):
                moves.append((row-1, collumn + 1))
            if(collumn - 1 >= 0):
                moves.append((row-1, collumn - 1))
            moves.append((row-2, collumn))
        elif row > 0:
            moves.append((row-1, collumn))
            if(collumn + 1 < collumnMax):
                moves.append((row-1, collumn + 1))
            
            if(collumn - 1 >= 0):
                moves.append((row-1, collumn - 1))
    
    #black or white rook moves
    if board[row][collumn] in ['r','R']:
        moves.extend(addVertical(row, collumn))
        moves.extend(addHorizontal(row, collumn))

    #black or white knight moves
    
    if board[row][collumn] in ['n', 'N']:
        up2 = row - 2
        down2 = row + 2
        up1 = row - 1
        down1 = row + 1
        right1 = collumn + 1
        left1 = collumn - 1
        right2 = collumn + 2
        left2 = collumn - 2

        #2 row, 1 collumn moves
        if up2 >= 0:
            if right1 < collumnMax:
                moves.append((up2, right1))
            if left1 >= 0:
                moves.append((up2, left1))
        if down2 < rowMax:
            if right1 < collumnMax:
                moves.append((down2, right1))
            if left1 >= 0:
                moves.append((down2, left1))

        #1 row, 2 collumn moves 
        if up1 >= 0:
            if right2 < collumnMax:
                moves.append((up1, right2))
            if left2 >= 0:
                moves.append((up1, left2))
        if down1 < rowMax:
            if right2 < collumnMax:
                moves.append((down1, right2))
            if left2 >= 0:
                moves.append((down1, left2))

    #white or black bishop moves
    if board[row][collumn] in ['b', 'B']:
        moves.extend(addDiagonal(row, collumn))

    #king moves
    if board[row][collumn] in ['k', 'K']:
        upRow = row - 1
        downRow = row + 1
        leftCollumn = collumn - 1
        rightCollumn = collumn + 1

        if(upRow >= 0):
            moves.append((upRow, collumn))
            if(leftCollumn >= 0):
                moves.append((upRow, leftCollumn))
            if(rightCollumn < collumnMax):
                moves.append((upRow, rightCollumn))
        if(downRow < rowMax):
            moves.append((downRow, collumn))
            if(leftCollumn >= 0):
                moves.append((downRow, leftCollumn))
            if(rightCollumn < collumnMax):
                moves.append((downRow, rightCollumn))
        if(leftCollumn >= 0):
            moves.append((row, leftCollumn))
        if(rightCollumn < collumnMax):
            moves.append((row, rightCollumn))

    
    #queen moves
    if board[row][collumn] in ['q','Q']:
        moves.extend(addHorizontal(row,collumn))
        moves.extend(addVertical(row,collumn))
        moves.extend(addDiagonal(row,collumn))
    



    

        

    return moves

def checkLegalMoves(row, col, moves):
    piece = board[row][col]
    legal = []

    #figure out friendly and enemy pieces
    friendly = whitePieces if piece in whitePieces else blackPieces
    enemy = blackPieces if piece in whitePieces else whitePieces

    #rook, bishop and queen
    if piece.lower() in ['r','b','q']:
        directions = []

        if piece.lower() in ['r','q']:  # rook/queen vertical & horizontal
            directions += [(1,0), (-1,0), (0,1), (0,-1)]
        if piece.lower() in ['b','q']:  # bishop/queen diagonals
            directions += [(1,1), (1,-1), (-1,1), (-1,-1)]

        for dr, dc in directions:
            r, c = row + dr, col + dc
            while 0 <= r < rowMax and 0 <= c < collumnMax:
                if board[r][c] in friendly:
                    break  # stop at friendly piece
                legal.append((r,c))
                if board[r][c] in enemy:
                    break  # stop after capture
                r += dr
                c += dc

    #pawn can only move diagonal if enemy
    elif piece in ['P','p']:
        for r, c in moves:
            if c == col:  #forward
                if board[r][c] == '.':
                    legal.append((r,c))
            else:  #diagonal 
                if board[r][c] in enemy:
                    legal.append((r,c))

    #knight and king only can move there if friendly not there
    else:
        for r, c in moves:
            if board[r][c] not in friendly:
                legal.append((r,c))

    return legal


r = 1
c = 0 
moves = BaseLegalMoves(r,c)
print(checkLegalMoves(r,c,moves))