import board

IMG_PATH="../../images/masyu/game2"

EXAMPLE_GAME="""
b,d,w,d,d,d,d,d
-,-,-,-,-,-,-,-
d,d,d,d,w,w,w,d
-,-,-,-,-,-,-,-
d,d,w,d,d,d,d,d
-,-,-,-,-,-,-,-
d,d,d,w,d,b,d,d
-,-,-,-,-,-,-,-
d,w,d,d,d,d,d,d
-,-,-,-,-,-,-,-
d,d,d,d,d,d,b,d
-,-,-,-,-,-,-,-
w,d,d,w,w,d,d,d
-,-,-,-,-,-,-,-
d,d,b,d,d,d,d,d
"""

game=board.create_game_from_string(EXAMPLE_GAME)
board.draw(game, output=f"{IMG_PATH}/1.png" )

moves=[ board.map_move(game, 1, 1, "E", "l"), board.map_move(game, 1, 2, "E", "l") ,
    board.map_move(game, 1, 1, "S", "l"), board.map_move(game, 2, 1, "S", "l")
]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/2.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)


moves=[ board.map_move(game, 8, 3, "N", "l"), board.map_move(game, 7, 3, "N", "l") ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/3.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)

moves=[ board.map_move(game, 6, 7, "W", "l"), board.map_move(game, 6, 6, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/4.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)

moves=[ board.map_move(game, 1, 3, "E", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/5.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_PASS)

moves=[ board.map_move(game, 1, 4, "S", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/6.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_TURN)

moves=[ board.map_move(game, 8, 1, "N", "l"), board.map_move(game, 7, 1, "N", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/7.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_PASS)

moves=[ board.map_move(game, 8, 1, "E", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/8.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

moves=[ board.map_move(game, 8, 4, "N", "l"), board.map_move(game, 7, 4, "N", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/9.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_PASS)

moves=[ board.map_move(game, 8, 5, "N", "l"), board.map_move(game, 7, 5, "N", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/10.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_PASS)

badmoves=[ board.map_move(game, 8, 3, "E", "l")]
badgame=board.apply_moves(game, badmoves)
moves=[ board.map_move(game, 8, 3, "W", "l"), board.map_move(game, 8, 2, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/11.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)
board.draw(badgame, output=f"{IMG_PATH}/11x.png", errors=board.strip_moves(badmoves) , move_name=f"{board.MOVE_BLACK_STEM} must go at least two")

moves=[ board.map_move(game, 8, 4, "E", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/12.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

badmoves=[board.map_move(game, 2, 4, "E", "l"), board.map_move(game, 2, 5, "E", "l"), board.map_move(game, 2, 6, "E", "l")]
moves=[ board.map_move(game, 1, 5, "S", "l"), board.map_move(game, 2, 5, "S", "l"), 
    board.map_move(game, 1, 6, "S", "l"), board.map_move(game, 2, 6, "S", "l"), 
    board.map_move(game, 1, 7, "S", "l"), board.map_move(game, 2, 7, "S", "l") 
]
badgame=board.apply_moves(game, badmoves)
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/13.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_TRIO)
board.draw(badgame, output=f"{IMG_PATH}/13x.png", errors=board.strip_moves(badmoves) , move_name="The middle white circle does not turn in time")

moves=[ board.map_move(game, 1, 5, "E", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/14.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

moves=[ board.map_move(game, 1, 7, "E", "l"), board.map_move(game, 1, 8, "S", "l"), board.map_move(game, 2, 8, "S", "l") ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/15.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

moves=[ board.map_move(game, 3, 5, "E", "x"), board.map_move(game, 3, 7, "E", "x")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/16.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_ISLAND)

moves=[ board.map_move(game, 3, 8, "S", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/17.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

badmoves=[board.map_move(game, 4, 6, "S", "l"), board.map_move(game, 5, 6, "S", "l")]
moves=[ board.map_move(game, 4, 6, "N", "l"), board.map_move(game, 3, 6, "N", "l")]
badgame=board.apply_moves(game, badmoves)
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/18.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)
board.draw(badgame, output=f"{IMG_PATH}/18x.png", errors=board.strip_moves(badmoves) , move_name=f"{board.MOVE_BLACK_STEM} hits pathj")

moves=[ board.map_move(game, 3, 7, "S", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/19.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

moves=[ board.map_move(game, 4, 6, "W", "l"), board.map_move(game, 4, 5, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/20.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_BLACK_STEM)

moves=[ board.map_move(game, 4, 4, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/21.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_PASS)

moves=[ board.map_move(game, 4, 3, "W", "x")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/22.png", checkmarks=board.strip_moves(moves) , move_name=f"{board.MOVE_WHITE_TURN} - cant go straight")

moves=[ board.map_move(game, 4, 7, "E", "x")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/23.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_ISLAND)

moves=[ board.map_move(game, 3, 5, "W", "l"), board.map_move(game, 4, 7, "S", "l"), board.map_move(game, 4, 8, "S", "l"), ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/24.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

moves=[ board.map_move(game, 5, 7, "E", "x")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/25.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_ISLAND)

moves=[ board.map_move(game, 5, 8, "S", "l"), board.map_move(game, 6, 8, "S", "l") ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/26.png", checkmarks=board.strip_moves(moves) , move_name=f"{board.MOVE_FOLLOW_PATH}, notice we cant move into black stem")

badmoves=[ board.map_move(game, 6, 7, "N", "l")]
moves=[board.map_move(game, 6, 7, "S", "l"), board.map_move(game, 7, 7, "S", "l")]
badgame=board.apply_moves(game, badmoves)
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/27.png", checkmarks=board.strip_moves(moves) , move_name=f"{board.MOVE_EVEN_ENDS} AND {board.MOVE_BLACK_STEM}")
board.draw(badgame, output=f"{IMG_PATH}/27x.png", errors=board.strip_moves(badmoves) , move_name=f"{board.MOVE_BLACK_STEM} leaves one one end in region")

moves=[ board.map_move(game, 7, 8, "S", "l"), board.map_move(game, 8, 7, "E", "l"),
    board.map_move(game, 5, 7, "W", "l"), board.map_move(game, 5, 6, "W", "l"),  board.map_move(game, 5, 5, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/28.png", checkmarks=board.strip_moves(moves) , move_name=f"{board.MOVE_FOLLOW_PATH}, notice we cant move into black stem")

moves=[ board.map_move(game, 5, 4, "S", "x")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/29.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_ISLAND)

moves=[ board.map_move(game, 6, 4, "W", "l"), board.map_move(game, 5, 4, "W", "l")]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/30.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

moves=[ board.map_move(game, 5, 1, "E", "l"), board.map_move(game, 5, 2, "E", "l")]
gamea1=board.apply_moves(game, moves)
board.draw(gamea1, output=f"{IMG_PATH}/31a.png", checkmarks=board.strip_moves(moves) , move_name=f"Assume {board.MOVE_WHITE_PASS}")

moves=[ board.map_move(gamea1, 5, 1, "S", "l")]
gamea1=board.apply_moves(gamea1, moves)
board.draw(gamea1, output=f"{IMG_PATH}/32a.png", errors=board.strip_moves(moves) , move_name=f"From assumption we make move [{board.MOVE_FOLLOW_PATH}] that creates an island")

moves=[ board.map_move(game, 4, 2, "S", "l"), board.map_move(game, 5, 2, "S", "l")]
gamea1=board.apply_moves(game, moves)
board.draw(gamea1, output=f"{IMG_PATH}/33.png", checkmarks=board.strip_moves(moves) , move_name=f"Inferred {board.MOVE_WHITE_PASS}")

moves=[ board.map_move(game, 4, 3, "S", "l"), board.map_move(game, 6, 1, "E", "l") ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/34.png", checkmarks=board.strip_moves(moves) , move_name=f"{board.MOVE_FOLLOW_PATH}, notice we cant move into black stem")

moves=[ board.map_move(game, 6, 2, "N", "l"), board.map_move(game, 5, 2, "N", "l") ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/35.png", checkmarks=board.strip_moves(moves) , move_name=f"{board.MOVE_FOLLOW_PATH} and {board.MOVE_WHITE_PASS}")

moves=[ board.map_move(game, 3, 2, "E", "l"), board.map_move(game, 3, 3, "E", "l") ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/36.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_WHITE_PASS)

moves=[ board.map_move(game, 2,4, "W", "l"), board.map_move(game, 2, 3, "W", "l") , board.map_move(game, 2, 2, "S", "l") ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/37.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)

moves=[ board.map_move(game, 4,2, "W", "l"), board.map_move(game, 4, 1, "N", "l") ]
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/38.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_FOLLOW_PATH)
