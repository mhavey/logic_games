import board

IMG_PATH="../../images/tango/game1"

EXAMPLE_GAME = """
m,s,b,b,b,b
-,-,-,-,-,-
b,b=b,b=b,b
-,-,-,-,-,-
b,b,b,b,m,s
-,-,-,-,-,-
s,s,b,b,b,b
-,-,-,-,-,-
b,b=b,b=b,b
-,-,-,-,-,-
b,b,b,b,s,m
"""

game=board.create_game_from_string(EXAMPLE_GAME)
board.draw(game, output=f"{IMG_PATH}/1.png" )

game=board.apply_moves(game, [ ["m", 4, 3]])
board.draw(game, output=f"{IMG_PATH}/2.png", checkmarks=[ [4, 3] ] , move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["m", 4, 6]])
board.draw(game, output=f"{IMG_PATH}/3.png", checkmarks=[ [4, 6] ], move_name=board.MOVE_END_SYMBOL )

gamex=board.apply_moves(game, [ ["m", 4, 4], ["m", 4, 5], ["s", 4, 6]])
board.draw(gamex, output=f"{IMG_PATH}/3x.png", errors=[ [4, 6] ], move_name=f"{board.MOVE_END_SYMBOL} results in trey" )

game=board.apply_moves(game, [ ["s", 5, 6]])
board.draw(game, output=f"{IMG_PATH}/4.png", checkmarks=[ [5, 6] ],  move_name=board.MOVE_SPLIT_TREY)

game=board.apply_moves(game, [ ["m", 5, 4], ["m", 5, 5]])
board.draw(game, output=f"{IMG_PATH}/5.png", checkmarks=[ [5, 4], [5, 5] ], move_name=board.MOVE_EQUALS )

game=board.apply_moves(game, [ ["s", 5, 2], ["s", 5, 3]])
board.draw(game, output=f"{IMG_PATH}/6.png", checkmarks=[ [5, 2], [5, 3] ], move_name=board.MOVE_EQUALS )

game=board.apply_moves(game, [ ["m", 5, 1]])
board.draw(game, output=f"{IMG_PATH}/7.png", checkmarks=[ [5, 1] ],  move_name=board.MOVE_BALANCE )

game=board.apply_moves(game, [ ["m", 3, 2], ["m", 6, 2]])
board.draw(game, output=f"{IMG_PATH}/8.png", checkmarks=[ [3, 2], [6, 2] ], move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["s", 4, 5]])
board.draw(game, output=f"{IMG_PATH}/9.png", checkmarks=[ [4, 5] ],   move_name=board.MOVE_SPLIT_TREY)

game=board.apply_moves(game, [ ["m", 2, 2]])
board.draw(game, output=f"{IMG_PATH}/10.png", checkmarks=[ [2, 2] ],   move_name=board.MOVE_BALANCE )

game=board.apply_moves(game, [ ["m", 2, 3]])
board.draw(game, output=f"{IMG_PATH}/11.png", checkmarks=[ [2, 3] ], move_name=board.MOVE_EQUALS )

game=board.apply_moves(game, [ ["s", 2, 4], ["s", 2, 5]])
board.draw(game, output=f"{IMG_PATH}/12.png", checkmarks=[ [2, 4], [2, 5] ] ,move_name=board.MOVE_EQUALS )

game=board.apply_moves(game, [ ["s", 2, 1]])
board.draw(game, output=f"{IMG_PATH}/13.png", checkmarks=[ [2, 1] ] , move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["m", 2, 6]])
board.draw(game, output=f"{IMG_PATH}/14.png", checkmarks=[ [2, 6] ],  move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["m", 3, 1], ["s", 3, 3]])
board.draw(game, output=f"{IMG_PATH}/15.png", checkmarks=[ [3, 1], [3, 3] ],   move_name=board.MOVE_SPLIT_TREY)

game=board.apply_moves(game, [ ["m", 1, 5], ["s", 1, 6], ["s", 6, 1]])
board.draw(game, output=f"{IMG_PATH}/16.png", checkmarks=[ [1, 5], [1, 6], [6, 1] ],  move_name=board.MOVE_BALANCE )

game=board.apply_moves(game, [ ["s", 3, 4], ["m", 4, 4]])
board.draw(game, output=f"{IMG_PATH}/17.png", checkmarks=[ [3, 4], [4, 4] ],  move_name=board.MOVE_BALANCE )

game=board.apply_moves(game, [ ["m", 1, 4], ["s", 6, 4]])
board.draw(game, output=f"{IMG_PATH}/18.png", checkmarks=[ [1, 4], [6, 4] ],  move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["s", 1, 3], ["m", 6, 3]])
board.draw(game, output=f"{IMG_PATH}/19.png", checkmarks=[ [1, 3], [6, 3] ],  move_name=board.MOVE_BLOCK_TREY)


