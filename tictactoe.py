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
    x_counter = 0
    o_counter = 0

    for row in board:
        for column in row:
            match column:
                case "X":
                    x_counter += 1
                case "O":
                    o_counter += 1
                case _:
                    continue
    
    if x_counter <= o_counter:
        return "X"
    else:
        return "O"



def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """

    possible_actions = set()
    
    for i in range(len(board)):
        for j in range(len(board)):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))
    
    return possible_actions



def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    if action[0] not in range(len(board)) or action[1] not in range(len(board)):
        raise Exception("Invalid action")
    
    row, column = action
    
    if board[row][column] != EMPTY:
        raise Exception("Invalid cell")

    result_board = [[], [], []]
    
    player_symbol = player(board)

    for i in range(len(board)):
        for j in range(len(board)):
            result_board[i].append(board[i][j])
    
    result_board[row][column] = player_symbol
    return result_board



def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    x_wins = check_win(board, X)
    o_wins = check_win(board, O)

    if x_wins:
        return X
    
    if o_wins:
        return O
    
    return None



def check_win(board, symbol):
    three_in_row = (symbol, symbol, symbol)

    if (board[0][0], board[0][1], board[0][2]) == three_in_row:
        return True
    elif (board[1][0], board[1][1], board[1][2]) == three_in_row:
        return True
    elif (board[2][0], board[2][1], board[2][2]) == three_in_row:
        return True
    elif (board[0][0], board[1][0], board[2][0]) == three_in_row:
        return True
    elif (board[0][1], board[1][1], board[2][1]) == three_in_row:
        return True
    elif (board[0][2], board[1][2], board[2][2]) == three_in_row:
        return True
    elif (board[0][0], board[1][1], board[2][2]) == three_in_row:
        return True
    elif (board[0][2], board[1][1], board[2][0]) == three_in_row:
        return True
    else:
        return False



def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) or not actions(board):
        return True
    
    return False



def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    match winner(board):
        case "X":
            return 1
        case "O":
            return -1
        case _:
            return 0



def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """

    if terminal(board):
        return None
    
    optimal_move = {
        "value" : 0,
        "action" : None   
    }

    player_actions = actions(board)
    
    match player(board):
        case "X":           

            for action in sorted(player_actions):
                if not optimal_move["action"]:
                    optimal_move["value"] = min_value(result(board, action))
                    optimal_move["action"] = action
                    continue
                
                value = min_value(result(board, action))
                if value > optimal_move["value"]:
                    optimal_move["value"] = value
                    optimal_move["action"] = action
                
        case "O":

            for action in sorted(player_actions):
                if not optimal_move["action"]:
                    optimal_move["value"] = max_value(result(board, action))
                    optimal_move["action"] = action
                    continue
                
                value = max_value(result(board, action))
                if value < optimal_move["value"]:
                    optimal_move["value"] = value
                    optimal_move["action"] = action
    
    return optimal_move["action"]



def min_value(board):
    v = 10000

    if terminal(board):
        return utility(board)
    
    player_actions = actions(board)

    for action in player_actions:
        v = min(v, max_value(result(board, action)))
    return v



def max_value(board):
    v = -10000

    if terminal(board):
        return utility(board)
    
    player_actions = actions(board)

    for action in player_actions:
        v = max(v, min_value(result(board, action)))
    return v