def create_board():
    board = [
        ["r", "n", "b", "q", "k", "b", "n", "r"],
        ["p", "p", "p", "p", "p", "p", "p", "p"],
        [".", ".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", ".", "."],
        ["P", "P", "P", "P", "P", "P", "P", "P"],
        ["R", "N", "B", "Q", "K", "B", "N", "R"],
    ]
    return board

def indexing():
    rows = ['8','7','6','5','4','3','2','1']
    columns = ['a','b','c','d','e','f','g','h']
    return rows,columns

def display_board(board):    
    row,column = indexing()
    for i in range(len(board)):
        print(row[i],' '.join(board[i]))
    print(' ',' '.join(column))

def index_to_square(position):
    r,c = position
    row,column = indexing()
    return f'{column[c]}{row[r]}'


def square_to_index(position):
    position = list(str(position))
    row,column = indexing()
    for i,val in enumerate(column):
        if val == position[0]:
            c = i
    for i,val in enumerate(row):
            if val == position[1]:
                r = i
    return (r,c)    

def move_piece(board,start,end):
    sr, sc = square_to_index(start)
    er, ec = square_to_index(end)
    board[er][ec] = board[sr][sc]
    board[sr][sc] = "."

def is_valid_square(square):
    if len(square) == 2:
        c,r = square
    else:
        return False
    row,column = indexing()
    return r in row and c in column

def colour_of(board,square):
    r,c = square
    if board[r][c].isupper():
        return 'White'
    elif board[r][c] == '.':
        return '.'
    else:
        return 'Black'
    
def piece_colour(board,square):
    r,c = square_to_index(square)
    return colour_of(board,(r,c))

def knight(board,square,chance):
    pr,pc = square_to_index(square)
    movement = []
    offset = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]
    for dr,dc in offset:
        new_pr = pr + dr
        new_pc = pc + dc
        if 0 <= new_pc < 8 and 0<= new_pr < 8 and (colour_of(board,(new_pr,new_pc)) != chance):
            movement.append((new_pr,new_pc))
    return movement

def king(board,square,chance):
    pr,pc = square_to_index(square)
    movement = []
    offset = [(1,0),(0,1),(-1,0),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)]
    for dr,dc in offset:
        new_pr = pr + dr
        new_pc = pc + dc
        if 0 <= new_pc < 8 and 0<= new_pr < 8 and (colour_of(board,(new_pr,new_pc)) != chance):
            movement.append((new_pr,new_pc))
    return movement

def pawn(board, square, chance):
    pr, pc = square_to_index(square)
    moves = []
    direction = -1 if chance == "White" else 1
    start_row = 6 if chance == "White" else 1
    r = pr + direction
    if 0 <= r < 8 and colour_of(board, (r, pc)) == '.':
        moves.append((r, pc))
        r2 = pr + 2 * direction
        if pr == start_row and colour_of(board, (r2, pc)) == '.':
            moves.append((r2, pc))
    for dc in (-1, 1):
        r, c = pr + direction, pc + dc
        if 0 <= r < 8 and 0 <= c < 8:
            target = colour_of(board, (r, c))
            if target != '.' and target != chance:
                moves.append((r, c))
    return moves

def slide(board,square,chance,directions):
    pr,pc = square_to_index(square)
    moves = []
    for dr,dc in directions:
        r = pr + dr
        c = pc + dc
        while (0<=r<8 and 0<=c<8):
            colour = colour_of(board,(r,c))
            if colour == '.':
                moves.append((r,c))
            elif colour != chance:
                moves.append((r,c))
                break
            else:
                break
            r += dr
            c += dc
    return moves

def rook(board,square,chance):
    return slide(board,square,chance,[(1,0),(0,1),(-1,0),(0,-1)])

def bishop(board,square,chance):
    return slide(board,square,chance,[(1,1),(-1,1),(-1,-1),(1,-1)])

def queen(board,square,chance):
    return slide(board,square,chance,[(1,1),(-1,1),(-1,-1),(1,-1),(1,0),(0,1),(-1,0),(0,-1)])

pieces = {
    'n' : knight,
    'k' : king,
    'p' : pawn,
    'r' : rook,
    'b':bishop,
    'q':queen
}

def find_king(board,chance):
    search = 'K' if chance == 'White' else 'k'
    for i in range(8):
        for j in range(8):
            if board[i][j] == search:
                r = i
                c = j
    return (r,c)

def is_attacked(board,row,column,by_colour):
    movemnet = []
    direction = 1 if by_colour == 'Black' else -1
    for i in range(8):
        for j in range(8):
            if colour_of(board,(i,j))  == by_colour:
                if board[i][j] == 'p' or board == 'P':
                    a = pieces[board[i][j].lower()](board,index_to_square((i,j)),by_colour)
                    for _ in a:
                        movemnet.append(a)
                    movemnet.append((i+direction,j+1),(i+direction,j-1))
                else:
                    a = pieces[board[i][j].lower()](board,index_to_square((i,j)),by_colour)
                    for _ in a:
                        movemnet.append(a)
    if (row,column) in movemnet:
        return True
    else:
        return False


board = create_board()
display_board(board)
i = 0
move = ['White','Black']
while True:
    print(f'{move[i]} to move....')
    user = input('whats ur move enter starting and ending(start end) or type quit: ').lower()
    if user == 'quit':
        break
    user = user.split()
    if len(user) != 2:
        print('input must have start and end...')
        continue
    start,end = user
    if not (is_valid_square(start) and is_valid_square(end)):
        print("Invalid square...")
        continue
    if piece_colour(board,start) == '.':
        print("No piece there")
        continue
    if piece_colour(board,start) != move[i]:
        print("Not ur piece...")
        continue
    if piece_colour(board,end) == move[i]:
        print('thats ur own piece...')
        continue
    sr,sc = square_to_index(start)
    er,ec = square_to_index(end)
    if board[sr][sc].lower() in pieces:
        possible_move = pieces[board[sr][sc].lower()](board,start,move[i])
        if ((er,ec) not in possible_move):
            print("Not a legal move....")
            continue
    move_piece(board,start,end)
    display_board(board)
    i = (i+1)%2 