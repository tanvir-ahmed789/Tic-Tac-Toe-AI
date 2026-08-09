"""
Tic Tac Toe AI Player
Alpha-Beta Pruning Minimax
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting board.
    """
    return [
        [EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY]
    ]


def player(board):
    """
    Returns player who has next turn.
    """

    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)

    return X if x_count <= o_count else O


def actions(board):
    """
    Returns possible moves.
    """

    return {
        (i, j)
        for i in range(3)
        for j in range(3)
        if board[i][j] == EMPTY
    }


def result(board, action):
    """
    Returns board after move.
    """

    if action not in actions(board):
        raise ValueError("Invalid action")

    new_board = [row.copy() for row in board]

    i, j = action

    new_board[i][j] = player(board)

    return new_board



def winner(board):
    """
    Returns winner X or O.
    """

    # Rows
    for row in board:
        if row[0] == row[1] == row[2] != EMPTY:
            return row[0]


    # Columns
    for col in range(3):
        if (
            board[0][col]
            == board[1][col]
            == board[2][col]
            != EMPTY
        ):
            return board[0][col]


    # Diagonal
    if (
        board[0][0]
        == board[1][1]
        == board[2][2]
        != EMPTY
    ):
        return board[0][0]


    if (
        board[0][2]
        == board[1][1]
        == board[2][0]
        != EMPTY
    ):
        return board[0][2]


    return None



def terminal(board):
    """
    Game finished or not.
    """

    return (
        winner(board) is not None
        or len(actions(board)) == 0
    )



def utility(board):
    """
    X win = 1
    O win = -1
    Draw = 0
    """

    win = winner(board)

    if win == X:
        return 1

    if win == O:
        return -1

    return 0



# ---------- ALPHA BETA MINIMAX ----------


def minimax(board):
    """
    Returns best move.
    """

    if terminal(board):
        return None


    current = player(board)


    if current == X:

        value = -math.inf
        best_move = None

        for action in actions(board):

            score = min_value(
                result(board, action),
                -math.inf,
                math.inf
            )

            if score > value:
                value = score
                best_move = action


        return best_move



    else:

        value = math.inf
        best_move = None


        for action in actions(board):

            score = max_value(
                result(board, action),
                -math.inf,
                math.inf
            )


            if score < value:
                value = score
                best_move = action


        return best_move



def max_value(board, alpha, beta):
    """
    Maximizer (X)
    """

    if terminal(board):
        return utility(board)


    value = -math.inf


    for action in actions(board):

        value = max(
            value,
            min_value(
                result(board, action),
                alpha,
                beta
            )
        )


        alpha = max(alpha, value)


        # Alpha Beta pruning
        if alpha >= beta:
            break


    return value



def min_value(board, alpha, beta):
    """
    Minimizer (O)
    """

    if terminal(board):
        return utility(board)


    value = math.inf


    for action in actions(board):

        value = min(
            value,
            max_value(
                result(board, action),
                alpha,
                beta
            )
        )


        beta = min(beta, value)


        # Alpha Beta pruning
        if alpha >= beta:
            break


    return value