import board

IMG_PATH="../../images/tango/game2"

EXAMPLE_GAME = """
b,m,s,b,m,b
-,-,-,-,-,-
m,b,b,b,b,s
-,-,-,-,-,-
m,b,b=b,b,b
-,-,x,x,-,-
b,b,b=b,b=b
-,-,-,-,-,-
s,b,b,b,b,b
-,-,-,=,-,-
b,m,b,b,b,b
"""

game=board.create_game_from_string(EXAMPLE_GAME)
board.draw(game, output=f"{IMG_PATH}/1.png" )

game=board.apply_moves(game, [ ["s", 1, 1], ["s", 4, 1]])
board.draw(game, output=f"{IMG_PATH}/2.png", checkmarks=[ [1, 1], [4, 1] ] , move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["m", 6, 1]])
board.draw(game, output=f"{IMG_PATH}/3.png", checkmarks=[ [6, 1] ] , move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["s", 6, 3]])
board.draw(game, output=f"{IMG_PATH}/4.png", checkmarks=[ [6, 3] ] , move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["m", 2, 3], ["m", 5, 3]])
board.draw(game, output=f"{IMG_PATH}/5.png", checkmarks=[ [2, 3], [5, 3] ] , move_name=board.MOVE_END_SYMBOL)

gamex=board.apply_moves(game, [ ["s", 2, 3], ["m", 3, 3], ["m", 4, 3]])
board.draw(gamex, output=f"{IMG_PATH}/5x.png", errors=[ [2, 3] ], move_name="End symbol results in trey" )

game=board.apply_moves(game, [ ["s", 2, 2]])
board.draw(game, output=f"{IMG_PATH}/6.png", checkmarks=[ [2,  2] ] , move_name=board.MOVE_SPLIT_TREY)

game=board.apply_moves(game, [ ["s", 5, 2]])
board.draw(game, output=f"{IMG_PATH}/7.png", checkmarks=[ [5, 2] ] , move_name=board.MOVE_END_SYMBOL)

game=board.apply_moves(game, [ ["m", 5, 6], ["s", 6, 6]])
board.draw(game, output=f"{IMG_PATH}/8.png", checkmarks=[ [5, 6], [6, 6] ] , move_name=board.MOVE_END_SYMBOL)

# assumption
gamel2=board.apply_moves(game, [ ["s", 4, 5], ["s", 4, 6]])
board.draw(gamel2, output=f"{IMG_PATH}/9_1_a.png", checkmarks=[ [4, 5], [4, 6] ] , move_name="Assumption: " + board.MOVE_EQUALS)

gamel2=board.apply_moves(gamel2, [ ["m", 4, 2], ["m", 4, 3], ["m", 4, 4]])
board.draw(gamel2, output=f"{IMG_PATH}/9_1_x.png", errors=[ [4, 5], [4, 6] ] , move_name="Balancing shows trey")

game=board.apply_moves(game, [ ["m", 4, 5], ["m", 4, 6]])
board.draw(game, output=f"{IMG_PATH}/9_2_inf.png", checkmarks=[ [4, 5], [4, 6] ] , move_name="Reductio " + board.MOVE_EQUALS)

game=board.apply_moves(game, [ ["s", 4, 3], ["s", 4, 4]])
board.draw(game, output=f"{IMG_PATH}/10.png", checkmarks=[ [4, 3], [4, 4] ] , move_name=board.MOVE_EQUALS)

game=board.apply_moves(game, [ ["m", 4, 2]])
board.draw(game, output=f"{IMG_PATH}/11.png", checkmarks=[ [4, 2]] , move_name=board.MOVE_SPLIT_TREY)

game=board.apply_moves(game, [ ["s", 3, 2], ["m", 3, 3]])
board.draw(game, output=f"{IMG_PATH}/12.png", checkmarks=[ [3, 2], [3, 3]] , move_name=board.MOVE_BALANCE)

game=board.apply_moves(game, [ ["m", 3, 4]])
board.draw(game, output=f"{IMG_PATH}/13.png", checkmarks=[ [3, 4]] , move_name=board.MOVE_EQUALS)

game=board.apply_moves(game, [ ["s", 3, 5], ["s", 3, 6] ])
board.draw(game, output=f"{IMG_PATH}/14.png", checkmarks=[ [3, 5], [3, 6]] , move_name=board.MOVE_BALANCE)

game=board.apply_moves(game, [ ["m", 1, 6] ])
board.draw(game, output=f"{IMG_PATH}/15.png", checkmarks=[ [1, 6]] , move_name=board.MOVE_BALANCE)

game=board.apply_moves(game, [ ["s", 1, 4] ])
board.draw(game, output=f"{IMG_PATH}/16.png", checkmarks=[ [1, 4]] , move_name=board.MOVE_BALANCE)

game=board.apply_moves(game, [ ["m", 5, 4], ["m", 6, 4] ])
board.draw(game, output=f"{IMG_PATH}/17.png", checkmarks=[ [5, 4], [6, 4]] , move_name=board.MOVE_EQUALS + " must be moon, sun would be trey")

game=board.apply_moves(game, [ ["s", 2, 4] ])
board.draw(game, output=f"{IMG_PATH}/18.png", checkmarks=[ [2, 4]] , move_name=board.MOVE_BALANCE)

game=board.apply_moves(game, [ ["m", 2, 5], ["s", 5, 5], ["s", 6, 5] ])
board.draw(game, output=f"{IMG_PATH}/19.png", checkmarks=[ [2, 5], [5, 5], [6, 5]] , move_name=board.MOVE_BALANCE)
