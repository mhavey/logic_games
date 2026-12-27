import board

IMG_PATH="../../images/queens/game1"

EXAMPLE_GAME = """
ba,ba,ba,bb,bb,ba,ba,ba
ba,ba,ba,ba,ba,bc,ba,ba
ba,ba,ba,ba,ba,bc,ba,bd
be,ba,ba,ba,ba,bc,ba,bd
be,ba,bf,bf,ba,ba,ba,ba
ba,ba,ba,ba,ba,bg,bg,bg
bh,ba,bh,ba,ba,bg,ba,bg
bh,bh,bh,ba,ba,ba,ba,ba
"""

game=board.create_game_from_string(EXAMPLE_GAME)
board.draw(game, output=f"{IMG_PATH}/1.png" )

moves=[[1,1], [1,2], [1,3], [1,6], [1,7], [1,8]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/2.png", checkmarks=moves  , move_name=board.MOVE_COLOR_OWNS_SEGMENT)

game=board.apply_moves(game, [ ["x", 2, 4], ["x", 2, 5] ])
board.draw(game, output=f"{IMG_PATH}/3.png", checkmarks=[ [2,4], [2,5] ] , move_name=board.MOVE_ALLOW_ESSENTIAL)

game=board.apply_moves(game, [ ["x", 7, 2], ["x", 7, 7] ])
board.draw(game, output=f"{IMG_PATH}/4.png", checkmarks=[ [7,2], [7,7] ] , move_name=board.MOVE_ALLOW_ESSENTIAL)

moves=[ [5,1], [5,2], [5,5], [5,6], [5,7], [5,8]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/5.png", checkmarks=moves , move_name=board.MOVE_COLOR_OWNS_SEGMENT)

moves=[[4,3], [4,4], [6,3], [6,4]]
game=board.apply_moves(game,board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/6.png", checkmarks=moves , move_name=board.MOVE_ALLOW_ESSENTIAL)

game=board.apply_moves(game, board.follow_through(game, 4, 1))
board.draw(game, output=f"{IMG_PATH}/7.png", checkmarks=[ [4,1 ]] , move_name=board.MOVE_PLACE_AND_FOLLOW)

game=board.apply_moves(game, board.follow_through(game, 3, 8))
board.draw(game, output=f"{IMG_PATH}/8.png", checkmarks=[ [3,8 ]] , move_name=board.MOVE_PLACE_AND_FOLLOW)

game=board.apply_moves(game, board.follow_through(game, 2, 6))
board.draw(game, output=f"{IMG_PATH}/9.png", checkmarks=[ [2,6 ]] , move_name=board.MOVE_PLACE_AND_FOLLOW)

game=board.apply_moves(game, board.follow_through(game, 6, 7))
board.draw(game, output=f"{IMG_PATH}/10.png", checkmarks=[ [6,7 ]] , move_name=board.MOVE_PLACE_AND_FOLLOW)

game=board.apply_moves(game, board.follow_through(game, 1, 4))
board.draw(game, output=f"{IMG_PATH}/11.png", checkmarks=[ [1,4 ]] , move_name=board.MOVE_PLACE_AND_FOLLOW)

game=board.apply_moves(game, board.follow_through(game, 5, 3))
board.draw(game, output=f"{IMG_PATH}/12.png", checkmarks=[ [5, 3 ]] , move_name=board.MOVE_PLACE_AND_FOLLOW)

game=board.apply_moves(game, board.follow_through(game, 8, 2))
board.draw(game, output=f"{IMG_PATH}/13.png", checkmarks=[ [8, 2 ]] , move_name=board.MOVE_PLACE_AND_FOLLOW)

game=board.apply_moves(game, board.follow_through(game, 7, 5))
board.draw(game, output=f"{IMG_PATH}/14.png", checkmarks=[ [7, 5 ]] , move_name=board.MOVE_PLACE_AND_FOLLOW)
