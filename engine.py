from main import PLAYER_ICON, PLAYER_START_X


def touching_edge(board, player):
    board = []
    within_border = True
    while within_border:
        if board[player["player_location_x"]][player['player_location_y']] == '#':
            within_border = False
    return board
          


def create_board(width, height):
    board = []
    boarder = ['#'] * width
    for row in range(height):
        line = []
        if row == 0 or row == height-1:
            board.append(boarder)
        else:
            for col in range(width):
                if col == 0 or col == width-1:
                    line.append('#')
                else:
                    line.append(' ')
            board.append(line)
    return board

def put_player_on_board(board, player):
    
    # '''
    # Modifies the game board by placing the player icon at its coordinates.

    # Args:
    # list: The game board
    # dictionary: The player information containing the icon and coordinates

    # Returns:
    # Nothing
    # '''
    pass


