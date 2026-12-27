import board

IMG_PATH="../../images/queens/game3"

# source https://queenspuzzlegame.com/linkedin-queens

EXAMPLE_GAME = """
ba,bb,bb,bb,bb,bb,bb,bb,bc,bd
ba,ba,ba,bb,bb,bb,bd,bd,bd,bd
ba,ba,ba,ba,ba,bb,be,bd,bd,bd
bf,ba,bg,ba,be,be,be,be,be,be
bf,ba,bg,ba,be,bg,bg,be,be,be
bf,ba,bg,ba,bh,bg,be,be,be,be
bf,bg,bg,bg,bg,bg,be,bg,be,be
bf,bi,bg,bi,bi,bg,bg,bg,bg,bg
bf,bi,bi,bi,bg,bg,bg,bg,bg,bj
bf,bf,bi,bi,bi,bg,bg,bg,bg,bg
"""

game=board.create_game_from_string(EXAMPLE_GAME)
board.draw(game, output=f"{IMG_PATH}/1.png" )

ftmoves=board.follow_through(game, 1, 9)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/2.png", checkmarks=[[1, 9]], move_name=board.MOVE_PLACE_AND_FOLLOW)

ftmoves=board.follow_through(game, 6, 5)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/3.png", checkmarks=[[6, 5]], move_name=board.MOVE_PLACE_AND_FOLLOW)

ftmoves=board.follow_through(game, 9, 10)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/4.png", checkmarks=[[9, 10]], move_name=board.MOVE_PLACE_AND_FOLLOW)

moves= [[ 2, 1], [2, 2], [2, 3], 
    [ 3, 1], [ 3, 2], [3, 3], [3, 4], [3, 7]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/5.png", checkmarks=moves , move_name=board.MOVE_NCOLOR_OWNS_SEGMENT)

moves= [[3, 6]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/6.png", checkmarks=moves , move_name=board.MOVE_ALLOW_ESSENTIAL)

moves= [[2, 7]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/7.png", checkmarks=moves , move_name=board.MOVE_COLOR_OWNS_SEGMENT)

ftmoves=board.follow_through(game, 3, 8)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/8.png", checkmarks=[[3, 8]], move_name=board.MOVE_PLACE_AND_FOLLOW)

moves= [[4, 3], [5, 3]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/9.png", checkmarks=moves , move_name=board.MOVE_ALLOW_ESSENTIAL)

moves= [[10, 2]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/10.png", checkmarks=moves , move_name=board.MOVE_COLOR_ONLY_SEGMENT)

# are there stock moves? - maybe, my eyes getting lost though

ftmoves=board.follow_through(game, 2, 6)
gamea1=board.apply_moves(game, ftmoves)
board.draw(gamea1, output=f"{IMG_PATH}/11_a.png", checkmarks=[[2, 6]], move_name=f"Assume - {board.MOVE_PLACE_AND_FOLLOW}")

ftmoves=board.follow_through(gamea1, 7, 7)
gamea1=board.apply_moves(gamea1, ftmoves)
board.draw(gamea1, output=f"{IMG_PATH}/12_a.png", checkmarks=[[7, 7]], move_name=f"Within the assumption -  {board.MOVE_PLACE_AND_FOLLOW}")

ftmoves=board.follow_through(gamea1, 8, 3)
gamea1=board.apply_moves(gamea1, ftmoves)
board.draw(gamea1, output=f"{IMG_PATH}/13_a.png", checkmarks=[[8, 3]], move_name=f"Within the assumption -  {board.MOVE_PLACE_AND_FOLLOW}")

ftmoves=board.follow_through(gamea1, 10, 4)
gamea1=board.apply_moves(gamea1, ftmoves)
board.draw(gamea1, output=f"{IMG_PATH}/14_a.png", checkmarks=[[10, 4]], move_name=f"Within the assumption -  {board.MOVE_PLACE_AND_FOLLOW}")

gamex=board.apply_moves(gamea1, [["q", 4, 1], ["q", 5, 2]])
board.draw(gamex, output=f"{IMG_PATH}/15_x.png", errors=[[4, 1], [5, 2]], move_name="Error - we cannot avoid adj queens")

# reductio
ftmoves=board.follow_through(game, 2, 4)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/16.png", checkmarks=[[2, 4]], move_name=f"Inferred from reductio - {board.MOVE_PLACE_AND_FOLLOW}")

moves= [[7, 2], [8, 2]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/17.png", checkmarks=moves , move_name=board.MOVE_COLOR_OWNS_SEGMENT)

ftmoves=board.follow_through(game, 10, 3)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/18.png", checkmarks=[[10, 3]], move_name=board.MOVE_PLACE_AND_FOLLOW)

moves= [[4, 1], [5, 1], [5, 7]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/19.png", checkmarks=moves , move_name=board.MOVE_ALLOW_ESSENTIAL)

ftmoves=board.follow_through(game, 5, 2)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/20.png", checkmarks=[[5, 2]] , move_name=f"{board.MOVE_COLOR_OWNS_SEGMENT} so {board.MOVE_PLACE_AND_FOLLOW}")

ftmoves=board.follow_through(game, 4, 6)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/21.png", checkmarks=[[4, 6]] , move_name=f"{board.MOVE_COLOR_OWNS_SEGMENT} so {board.MOVE_PLACE_AND_FOLLOW}")

ftmoves=board.follow_through(game, 8, 7)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/22.png", checkmarks=[[8, 7]] , move_name=board.MOVE_PLACE_AND_FOLLOW)

ftmoves=board.follow_through(game, 7, 1)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/23.png", checkmarks=[[7, 1]] , move_name=board.MOVE_PLACE_AND_FOLLOW)
