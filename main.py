# I. sa se miste pe harta
# II. atunci cand merge deasupra la 3 (armura) sa ii creasca viata

import util
import engine
import ui

PLAYER_ICON = '@'
PLAYER_START_X = 3
PLAYER_START_Y = 3
ICON_EMPTY_SPACE = '.'
BOARD_WIDTH = 10
BOARD_HEIGHT = 10


def create_player():
    '''
    Creates a 'player' dictionary for storing all player related informations - i.e. player icon, player position.
    Fell free to extend this dictionary!

    Returns:
    dictionary
    '''
    return {
        "life": 10,
        "player_location_x": 3,
        "player_location_y": 3,
    }
    pass


def main():
    player = create_player()
    board = engine.create_board(BOARD_WIDTH, BOARD_HEIGHT)
    engine.put_player_on_board(board, player)
    is_running = True
    board[PLAYER_START_X][PLAYER_START_Y] = PLAYER_ICON
    ui.display_board(board)
    while is_running:
        #engine.touching_edge(board, player)
        key = util.key_pressed()
        util.clear_screen()
        if key == 'q':
            is_running = False
        elif key == 's':
            board[player["player_location_x"]][player['player_location_y']] = ICON_EMPTY_SPACE #remove previous position
            player["player_location_x"] += 1 # validez sa nu ies din harta
        elif key == 'w':
            board[player["player_location_x"]][player['player_location_y']] = ICON_EMPTY_SPACE #remove previous position
            player["player_location_x"] -= 1 # validez sa nu ies din harta
        elif key == 'd':
            board[player["player_location_x"]][player['player_location_y']] = ICON_EMPTY_SPACE #remove previous position
            player["player_location_y"] += 1 # validez sa nu ies din harta
        elif key == 'a':
            board[player["player_location_x"]][player['player_location_y']] = ICON_EMPTY_SPACE #remove previous position
            player["player_location_y"] -= 1 # validez sa nu ies din harta

        # II. conditii pentru ce stats se modifica
        if board[player["player_location_x"]][player['player_location_y']] == 3:
            player["life"] += 20
        elif board[player["player_location_x"]][player['player_location_y']] == 2:
            player["life"] -= 20
            if player["life"] <1:
                print("You died!")
                is_running = False
        board[player["player_location_x"]][player['player_location_y']] = PLAYER_ICON
        ui.display_board(board)


if __name__ == '__main__':
    main()