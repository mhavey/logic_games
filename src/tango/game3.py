import board

IMG_PATH="../../images/tango/game3"

EXAMPLE_GAME = """
s,s,m,s,b,b
-,-,-,-,-,-
m,bxb,b,b,b
-,x,-,-,-,-
s,b,bxb,b,b
-,-,x,_,-,-
s,b,b,bxb,b
-,-,-,x,-,-
b,b,b,b,b=b
-,-,-,-,x,-
b,b,b,b,b,b
"""

game=board.create_game_from_string(EXAMPLE_GAME)
board.draw(game, output=f"{IMG_PATH}/1.png" )

game=board.apply_moves(game, [ ["m", 5, 1]])
board.draw(game, output=f"{IMG_PATH}/2.png", checkmarks=[ [5, 1] ] , move_name=board.MOVE_BLOCK_TREY)

gamex=board.apply_moves(game, [ ["m", 5, 5], ["m", 5, 6]])
board.draw(gamex, output=f"{IMG_PATH}/3a.png", checkmarks=[ [5, 5] , [5, 6]] , move_name=f"Assume - {board.MOVE_EQUALS}")

gamex=board.apply_moves(gamex, [ ["s", 5, 2], ["s", 5, 3], ["s", 5, 4]])
board.draw(gamex, output=f"{IMG_PATH}/3a_x.png", errors=[ [5, 5] , [5, 6]] , move_name=f"Assume - {board.MOVE_EQUALS} leads to trey")

game=board.apply_moves(game, [ ["s", 5, 5], ["s", 5, 6]])
board.draw(game, output=f"{IMG_PATH}/3inf.png", checkmarks=[ [5, 5] , [5, 6]] , move_name=f"reductio")

game=board.apply_moves(game, [ ["m", 5, 4]])
board.draw(game, output=f"{IMG_PATH}/4.png", checkmarks=[ [5,4]] , move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["m", 6, 5], ["s", 4, 4], ["m", 4, 5] ])
board.draw(game, output=f"{IMG_PATH}/5.png", checkmarks=[ [6,5], [4,4], [4,5]] , move_name=board.MOVE_INEQUALS)

game=board.apply_moves(game, [ ["m", 1, 5],  ["m", 1, 6] ])
board.draw(game, output=f"{IMG_PATH}/6.png", checkmarks=[  [1,5], [1,6]] , move_name=board.MOVE_BALANCE)

game=board.apply_moves(game, [ ["s", 2, 5],  ["s", 3, 5] ])
board.draw(game, output=f"{IMG_PATH}/7.png", checkmarks=[  [2,5], [3,5]] , move_name=board.MOVE_BALANCE)

gamex=board.apply_moves(game, [ ["s", 3, 2]])
board.draw(gamex, output=f"{IMG_PATH}/8a.png", checkmarks=[ [3, 2]] , move_name="Assume")

gamex=board.apply_moves(gamex, [ ["s", 3, 3], ["m", 3, 4]])
board.draw(gamex, output=f"{IMG_PATH}/8a_x.png", errors=[ [3, 2]] , move_name=f"Assume - too many suns")

game=board.apply_moves(game, [ ["m", 3, 2]])
board.draw(game, output=f"{IMG_PATH}/8inf.png", checkmarks=[ [3,2]] , move_name=f"reductio")

game=board.apply_moves(game, [ ["s", 2, 2], ["m", 2, 3]])
board.draw(game, output=f"{IMG_PATH}/9.png", checkmarks=[ [2, 2], [2, 3]] , move_name=board.MOVE_INEQUALS)

game=board.apply_moves(game, [ ["s", 3, 3]])
board.draw(game, output=f"{IMG_PATH}/10.png", checkmarks=[ [3, 3]] , move_name=board.MOVE_BLOCK_TREY)

game=board.apply_moves(game, [ ["m", 3, 4], ["m", 4, 3]])
board.draw(game, output=f"{IMG_PATH}/11.png", checkmarks=[ [3, 4], [4, 3]] , move_name=board.MOVE_INEQUALS)

game=board.apply_moves(game, [ ["s", 5, 3], ["s", 6, 3], ["m", 3, 6], ["m", 6, 1]])
board.draw(game, output=f"{IMG_PATH}/12.png", checkmarks=[ [5, 3], [6, 3], [3, 6], [6, 1]] , move_name=board.MOVE_BALANCE)

game=board.apply_moves(game, [ ["m", 5, 2]])
board.draw(game, output=f"{IMG_PATH}/13.png", checkmarks=[ [5, 2]] , move_name=board.MOVE_BALANCE)

game=board.apply_moves(game, [ ["s", 2, 6], ["s", 4, 2]])
board.draw(game, output=f"{IMG_PATH}/14.png", checkmarks=[ [2, 6], [4, 2]] , move_name=board.MOVE_SPLIT_TREY)

game=board.apply_moves(game, [ ["m", 2, 4], ["m", 4, 6], ["m", 6, 2]])
board.draw(game, output=f"{IMG_PATH}/15.png", checkmarks=[ [2, 4], [4, 6], [6, 2]] , move_name=board.MOVE_BALANCE)

game=board.apply_moves(game, [ ["s", 6, 4], ["s", 6, 6]])
board.draw(game, output=f"{IMG_PATH}/16.png", checkmarks=[ [6, 4], [6, 6] ] , move_name=board.MOVE_BALANCE)
