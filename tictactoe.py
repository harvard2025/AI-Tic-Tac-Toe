"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    """
    [
        [X, 0, EMPTY],
        [X, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY],
    ]
    """
    
    X_count = sum(row.count(X) for row in board)
    O_count = sum(row.count(O) for row in board)
    return O if X_count > O_count else X
    



def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    """
    [
        [X, 0, EMPTY],
        [X, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY],
    ]
    """
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] == EMPTY}
        

    


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    """
    [
        [X, 0, EMPTY],
        [X, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY],
    ]

    action = (1, 1)
    """
    i, j = action
    if board[i][j] is not EMPTY:
        raise ValueError("Invalid action")
    new_board = [row[:] for row in board]
    new_board[i][j] = player(board)
    return new_board

    



def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for row in board:
        if row[0] is not None and row[0] == row[1] == row[2]:
            return row[0]

    for j in range(3):
        if board[0][j] is not None and board[0][j] == board[1][j] == board[2][j]:
            return board[0][j]
    if board[0][0] is not None and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]
    if board[0][2] is not None and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]
    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    return winner(board) is not None or all(cell is not EMPTY for row in board for cell in row)





def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    win = winner(board)
    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0



def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if player(board) == X:
        # MAX
        best_v = -math.inf
        best_action = None
        for a in actions(board):
            value = MIN_VALUE(result(board, a))
            if best_v < value:
                best_v = value
                best_action = a
        return best_action

    else:
        # MIN
        lowest_v = math.inf
        lowest_action = None
        for a in actions(board):
            value = MAX_VALUE(result(board, a))
            if lowest_v > value:
                lowest_v = value
                lowest_action = a
        return lowest_action


def MAX_VALUE(board):
    if terminal(board):
        return utility(board)
    v = -math.inf
    for a in actions(board):
        v = max(v, MIN_VALUE(result(board, a)))
    return v

def MIN_VALUE(board):
    if terminal(board):
        return utility(board)
    v = math.inf
    for a in actions(board):
        v = min(v, MAX_VALUE(result(board, a)))
    return v
