import util
import engine
import ui
import emoji
import random

PLAYER_ICON = "\U0001F9D9"
PLAYER_START_X = 3
PLAYER_START_Y = 3
ICON_EMPTY_SPACE = ' '
BOARD_WIDTH = 20
BOARD_HEIGHT = 20
BOSS_LOCATION_X = 15
BOSS_LOCATION_Y = 15
BOSS_ICON = "\U0001F608"
SWORD_LOCATION_X = 9
SWORD_LOCATION_Y = 9
SWORD_ICON = '\U0001FA84'


def create_boss():
    return {
        "hp": 100,
        "boss_location_x": 27,
        "boss_location_y": 27,
    }


def create_player():
    return {
        "life": 10,
        "player_location_x": 3,
        "player_location_y": 3,
    }


def stats():



def main():
    player = create_player()
    boss = create_boss()
    board = engine.create_board(BOARD_WIDTH, BOARD_HEIGHT)
    engine.put_player_on_board(board, player)
    #engine.put_boss_on_board(board, boss)
    is_running = True
    board[PLAYER_START_X][PLAYER_START_Y] = PLAYER_ICON
    board[BOSS_LOCATION_X][BOSS_LOCATION_Y] = BOSS_ICON
    board[SWORD_LOCATION_X][SWORD_LOCATION_Y] = SWORD_ICON
    # engine.touching_edge
    ui.display_board(board)
    while is_running:
        boss_hp = create_boss()
        player_hp = create_player()
        print(boss_hp)
        print(player_hp)
        key = util.key_pressed()
        util.clear_screen()
        if key == 'q':
            is_running = False
        elif key == 's':
            next_position_x = player["player_location_x"] + 1
            next_position_y = player['player_location_y']

            # if board[player["player_location_x"]][player["player_location_y"]] == board[SWORD_LOCATION_X][SWORD_LOCATION_Y]:
                
            # board[player["player_location_x"]][player['player_location_y']] = ICON_EMPTY_SPACE #remove previous position
            # player["player_location_x"] += 1 # validez sa nu ies din harta
        elif key == 'w':
            next_position_x = player["player_location_x"] - 1
            next_position_y = player['player_location_y']

            # if board[player["player_location_x"]][player["player_location_y"]] == board[SWORD_LOCATION_X][SWORD_LOCATION_Y]:
                
            # board[player["player_location_x"]][player['player_location_y']] = ICON_EMPTY_SPACE #remove previous position
            # player["player_location_x"] -= 1 # validez sa nu ies din harta
        elif key == 'd':
            next_position_x = player["player_location_x"]
            next_position_y = player['player_location_y'] + 1

            # if board[player["player_location_x"]][player["player_location_y"]] == board[SWORD_LOCATION_X][SWORD_LOCATION_Y]:
                
            # board[player["player_location_x"]][player['player_location_y']] = ICON_EMPTY_SPACE #remove previous position
            # player["player_location_y"] += 1 # validez sa nu ies din harta
        elif key == 'a':
            next_position_x = player["player_location_x"]
            next_position_y = player['player_location_y'] - 1

            # if board[player["player_location_x"]][player["player_location_y"]] == board[SWORD_LOCATION_X][SWORD_LOCATION_Y]:
                
            # board[player["player_location_x"]][player['player_location_y']] = ICON_EMPTY_SPACE #remove previous position
            # player["player_location_y"] -= 1 # validez sa nu ies din harta

        # II. conditii pentru ce stats se modifica
        if board[next_position_x][next_position_y] != '#':
            if key == 's':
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