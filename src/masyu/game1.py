import board

IMG_PATH="../../images/masyu/game1"

EXAMPLE_GAME="""
b,d,d,d,w,d
-,-,-,-,-,-
w,d,w,d,d,w
-,-,-,-,-,-
d,d,d,d,d,d
-,-,-,-,-,-
d,d,d,d,b,w
-,-,-,-,-,-
d,b,w,d,w,d
-,-,-,-,-,-
d,d,d,d,d,d
"""

game=board.create_game_from_string(EXAMPLE_GAME)
board.draw(game, output=f"{IMG_PATH}/1.png" )

moves=[ board.map_move(game, 1, 1, "E", "l"), board.map_move(game, 1, 2, "E", "l") ,
    board.map_move(game, 1, 1, "S", "l"), board.map_move(game, 2, 1, "S", "l")
]
game=board.apply_moves(game, moves, followthrough=False)
board.draw(game, output=f"{IMG_PATH}/2.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)

moves=board.build_illegal_path_list(game)
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/2x.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_ILLEGAL_PATH)

moves=[ board.map_move(game, 5, 2, "E", "l"), board.map_move(game, 5, 3, "E", "l") ,
    board.map_move(game, 5, 2, "N", "l"), board.map_move(game, 4, 2, "N", "l")
]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/3.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)


moves=[ board.map_move(game, 4, 5, "W", "l"), board.map_move(game, 4, 4, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/4.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)

moves=[ board.map_move(game, 1, 4, "E", "l"), board.map_move(game, 1, 5, "E", "l") ,
    board.map_move(game, 1, 6, "S", "l"), board.map_move(game, 2, 6, "S", "l"), 
    board.map_move(game, 3, 6, "S", "l"), board.map_move(game, 4, 6, "S", "l")
]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/5.png", checkmarks=board.strip_moves(moves)[0:2] , move_name=board.MOVE_WHITE_PASS)
board.draw(game, output=f"{IMG_PATH}/6.png", checkmarks=board.strip_moves(moves)[2:4] , move_name=board.MOVE_WHITE_PASS)
board.draw(game, output=f"{IMG_PATH}/7.png", checkmarks=board.strip_moves(moves)[4:6] , move_name=board.MOVE_WHITE_PASS)

moves=[ board.map_move(game, 5, 6, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/8.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_TURN)

moves=[ board.map_move(game, 5, 5, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/9.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_PASS)

moves=[ board.map_move(game, 4, 5, "N", "l"), board.map_move(game, 3, 5, "N", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/10.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)

# illegals because that part of the grid is a dead end
deads=[ [3, 1, "S"], [4, 1, "S"], [5, 1, "S"], [6, 1, "E"], [6, 2, "E"], [6, 3, "E"], [6, 4, "E"], [6, 5, "E"]]
moves = [board.map_move(game, *d, "x") for d in deads]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/11.png", checkmarks=board.strip_moves(moves) , move_name=f"{board.MOVE_ILLEGAL_PATH} dead end")

moves=[ board.map_move(game, 3, 1, "E", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/12.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

# another illegal
deads=[ [2, 2, "E"]]
moves = [board.map_move(game, *d, "x") for d in deads]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/13.png", checkmarks=board.strip_moves(moves) , move_name=f"{board.MOVE_ILLEGAL_PATH} dead end")

moves=[ board.map_move(game, 1, 3, "S", "l"), board.map_move(game, 2, 3, "S", "l") ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/14.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_PASS)

moves=[ board.map_move(game, 4, 3, "N", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/15.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

moves=[ board.map_move(game, 2, 5, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/16.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

moves=[ board.map_move(game, 2, 4, "N", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/17.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)
