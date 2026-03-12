# Chess board setup
class Board:
    def __init__(self):
        self.grid = [
            ['r','n','b','q','k','b','n','r'],#0
            ['p','p','p','p','p','p','p','p'],#1
            ['.','.','.','.','.','.','.','.'],#2
            ['.','.','.','.','.','.','.','.'],#3
            ['.','.','.','.','.','.','.','.'],#4
            ['.','.','.','.','.','.','.','.'],#5
            ['P','P','P','P','P','P','P','P'],#6
            ['R','N','B','Q','K','B','N','R'] #7
        ]    #0  #1  #2  #3  #4  #5  #6  #7

        self.rowMax = len(self.grid) #number of rows
        self.collumnMax = len(self.grid[0]) #number of columns

    

        self.whitePieces = ['R','N','B','Q','K','P'] #all white pieces
        self.blackPieces = ['r','n','b','q','k','p'] #all black pieces
        
    def __getitem__(self, idx):
        return self.grid[idx]

    def get_piece(self, row, col):
        return self.grid[row][col] #return piece at location

    def is_enemy(self, piece, row, col):
        if piece in self.whitePieces:
            return self.grid[row][col] in self.blackPieces
        else:
            return self.grid[row][col] in self.whitePieces

    def is_friendly(self, piece, row, col):
        if piece in self.whitePieces:
            return self.grid[row][col] in self.whitePieces
        else:
            return self.grid[row][col] in self.blackPieces


# Base Piece class
class Piece:
    def __init__(self, row, col, board):
        self.row = row #piece row
        self.col = col #piece column
        self.board = board #reference to board

    def BaseLegalMoves(self):
        return [] #default overridden in subclasses

    def LegalMoves(self):
        piece = self.board.get_piece(self.row, self.col) #current piece
        moves = self.BaseLegalMoves() #get base moves
        legal = [] #legal moves to return

        friendly = self.board.whitePieces if piece in self.board.whitePieces else self.board.blackPieces
        enemy = self.board.blackPieces if piece in self.board.whitePieces else self.board.whitePieces

        # sliding pieces rook, bishop, queen
        if piece.lower() in ['r','b','q']:
            directions = []

            if piece.lower() in ['r','q']:  #rook/queen vertical & horizontal
                directions += [(1,0), (-1,0), (0,1), (0,-1)]

            if piece.lower() in ['b','q']:  #bishop/queen diagonals
                directions += [(1,1), (1,-1), (-1,1), (-1,-1)]

            for dr, dc in directions:
                r, c = self.row + dr, self.col + dc
                while 0 <= r < self.board.rowMax and 0 <= c < self.board.collumnMax:
                    if self.board.is_friendly(piece,r,c): #stop at friendly piece
                        break

                    legal.append((r,c)) #add move

                    if self.board.is_enemy(piece,r,c): #stop after capture
                        break

                    r += dr
                    c += dc

        #pawn moves
        elif piece in ['P','p']:
            for r,c in moves:
                if c == self.col:  #forward
                    if self.board.get_piece(r,c) == '.':
                        legal.append((r,c))
                else:  #diagonal captures
                    if self.board.is_enemy(piece,r,c):
                        legal.append((r,c))

        #knight and king moves
        else:
            for r,c in moves:
                if not self.board.is_friendly(piece,r,c): #cannot move to friendly spot
                    legal.append((r,c))

        return legal


# Pawn piece
class Pawn(Piece):
    def BaseLegalMoves(self):
        moves = []
        piece = self.board.get_piece(self.row, self.col)

        #black pawn moves
        if piece == 'p':
            if self.row == 1:
                moves.append((self.row+1, self.col))
                if self.col + 1 < self.board.collumnMax:
                    moves.append((self.row+1, self.col+1)) #capture diagonal right
                if self.col - 1 >= 0:
                    moves.append((self.row+1, self.col-1)) #capture diagonal left
                moves.append((self.row+2, self.col)) #initial double move

            elif self.row < self.board.rowMax - 1:
                moves.append((self.row+1, self.col))
                if self.col + 1 < self.board.collumnMax:
                    moves.append((self.row+1, self.col+1))
                if self.col - 1 >= 0:
                    moves.append((self.row+1, self.col-1))

        #white pawn moves
        if piece == 'P':
            if self.row == 6:
                moves.append((self.row-1, self.col))
                if self.col + 1 < self.board.collumnMax:
                    moves.append((self.row-1, self.col+1))
                if self.col - 1 >= 0:
                    moves.append((self.row-1, self.col-1))
                moves.append((self.row-2, self.col))
            elif self.row > 0:
                moves.append((self.row-1, self.col))
                if self.col + 1 < self.board.collumnMax:
                    moves.append((self.row-1, self.col+1))
                if self.col - 1 >= 0:
                    moves.append((self.row-1, self.col-1))

        return moves


#Rook piece
class Rook(Piece):
    def BaseLegalMoves(self):
        moves = []

        #vertical moves
        for i in range(self.row+1, self.board.rowMax):
            moves.append((i,self.col))
        for i in range(0,self.row):
            moves.append((i,self.col))

        #horizontal moves
        for i in range(self.col+1,self.board.collumnMax):
            moves.append((self.row,i))
        for i in range(0,self.col):
            moves.append((self.row,i))

        return moves


#Bishop piece
class Bishop(Piece):
    def BaseLegalMoves(self):
        moves = []

        #diagonal moves
        i = 1
        while self.row+i < self.board.rowMax and self.col+i < self.board.collumnMax:
            moves.append((self.row+i,self.col+i))
            i += 1

        i = 1
        while self.row+i < self.board.rowMax and self.col-i >= 0:
            moves.append((self.row+i,self.col-i))
            i += 1

        i = 1
        while self.row-i >= 0 and self.col+i < self.board.collumnMax:
            moves.append((self.row-i,self.col+i))
            i += 1

        i = 1
        while self.row-i >= 0 and self.col-i >= 0:
            moves.append((self.row-i,self.col-i))
            i += 1

        return moves


#Knight piece
class Knight(Piece):
    def BaseLegalMoves(self):
        moves = []

        positions = [
            (self.row-2,self.col-1),(self.row-2,self.col+1),
            (self.row+2,self.col-1),(self.row+2,self.col+1),
            (self.row-1,self.col-2),(self.row-1,self.col+2),
            (self.row+1,self.col-2),(self.row+1,self.col+2)
        ]

        for r,c in positions:
            if 0 <= r < self.board.rowMax and 0 <= c < self.board.collumnMax:
                moves.append((r,c))

        return moves


#King piece
class King(Piece):
    def BaseLegalMoves(self):
        moves = []

        for dr in [-1,0,1]:
            for dc in [-1,0,1]:
                if dr==0 and dc==0:
                    continue
                r = self.row+dr
                c = self.col+dc
                if 0 <= r < self.board.rowMax and 0 <= c < self.board.collumnMax:
                    moves.append((r,c))

        return moves


#Queen piece
class Queen(Piece):
    def BaseLegalMoves(self):
        moves = []
        moves.extend(Rook(self.row,self.col,self.board).BaseLegalMoves()) # add rook moves
        moves.extend(Bishop(self.row,self.col,self.board).BaseLegalMoves()) # add bishop moves
        return moves



board = Board()  # your Board object with __getitem__

pieces = []  # list of all piece objects

for row in range(board.rowMax):
    for col in range(board.collumnMax):
        piece_symbol = board[row][col]  # now __getitem__ works

        if piece_symbol == 'p':  # black pawn
            pieces.append(Pawn(row, col, board))
        elif piece_symbol == 'P':  # white pawn
            pieces.append(Pawn(row, col, board))
        elif piece_symbol in ['r', 'R']:  # rook
            pieces.append(Rook(row, col, board))
        elif piece_symbol in ['n', 'N']:  # knight
            pieces.append(Knight(row, col, board))
        elif piece_symbol in ['b', 'B']:  # bishop
            pieces.append(Bishop(row, col, board))
        elif piece_symbol in ['q', 'Q']:  # queen
            pieces.append(Queen(row, col, board))
        elif piece_symbol in ['k', 'K']:  # king
            pieces.append(King(row, col, board))

# test print
for p in pieces:
    print(f"{p.__class__.__name__} at ({p.row},{p.col}) legal moves: {p.LegalMoves()}")

