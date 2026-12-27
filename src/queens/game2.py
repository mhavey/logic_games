import board

IMG_PATH="../../images/queens/game2"

EXAMPLE_GAME = """
ba,ba,ba,ba,bb,bc,bc,bc,bc
ba,ba,ba,bb,bb,bb,bc,bc,bc
ba,ba,bd,bd,bd,be,be,bc,bc
ba,ba,ba,be,be,be,bc,bc,bc
ba,ba,bf,bf,bf,bg,bg,bc,bc
ba,bf,bf,bf,bh,bg,bg,bc,bc
ba,ba,ba,bh,bh,bg,bc,bc,bc
ba,ba,bi,bi,bi,bi,bi,bc,bc
ba,bi,bi,bi,bi,bi,bi,bi,bc
"""

game=board.create_game_from_string(EXAMPLE_GAME)
board.draw(game, output=f"{IMG_PATH}/1.png" )

moves= [[ 1, 2], [1, 3], [ 1, 4], 
    [ 2, 2], [ 2, 3], 
    [ 3, 2], 
    [ 4, 2], [ 4, 3], 
    [ 5, 2], 
    [ 7, 2], [ 7, 3], 
    [ 8, 2], 
    [ 1, 6], [ 1, 7], [ 1, 8], 
    [ 2, 7], [ 2, 8], 
    [ 3, 8],
    [ 4, 7],  [ 4, 8], 
    [ 5, 8],
    [ 6, 8],
    [ 7, 7],  [ 7, 8],
    [ 8, 8]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/2.png", checkmarks=moves , move_name=board.MOVE_COLOR_ONLY_SEGMENT)

moves=[ [3,1], [3,2], [3, 6], [3, 7], [3, 8], [3, 9]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/3.png", checkmarks=moves, move_name=board.MOVE_COLOR_OWNS_SEGMENT)

moves=[ [2, 4], [4, 4]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/4.png", checkmarks=moves, move_name=board.MOVE_ALLOW_ESSENTIAL)

moves=[ [4,1], [4, 9]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/5.png", checkmarks=moves, move_name=board.MOVE_COLOR_OWNS_SEGMENT)

moves=[ [3, 5], [5, 5], [5, 6]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/6.png", checkmarks=moves, move_name=board.MOVE_ALLOW_ESSENTIAL)

moves=[ [8, 5], [7, 6], [6, 4]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/7.png", checkmarks=moves, move_name=board.MOVE_ALLOW_ESSENTIAL)

moves=[ [5,1], [6,1], [6,5], [5,9], [6,9]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/8.png", checkmarks=moves, move_name=board.MOVE_NCOLOR_ONLY_SEGMENT)

ftmoves=board.follow_through(game, 9, 8)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/9.png", checkmarks=[[9,8]], move_name=board.MOVE_PLACE_AND_FOLLOW)

moves=[ [7,1], [7, 9]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/10.png", checkmarks=moves, move_name=board.MOVE_COLOR_OWNS_SEGMENT)

ftmoves=board.follow_through(game, 8, 1)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/11.png", checkmarks=[[8,1]], move_name=board.MOVE_PLACE_AND_FOLLOW)

moves=[ [6,6]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/12.png", checkmarks=moves, move_name=board.MOVE_COLOR_ONLY_SEGMENT)

moves=[ [7, 5]]
game=board.apply_moves(game, board.cross_moves(moves))
board.draw(game, output=f"{IMG_PATH}/13.png", checkmarks=moves, move_name=board.MOVE_NCOLOR_ONLY_SEGMENT)

ftmoves=board.follow_through(game, 7, 4)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/14.png", checkmarks=[[7, 4]], move_name=board.MOVE_PLACE_AND_FOLLOW)

ftmoves=board.follow_through(game, 3, 3)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/15.png", checkmarks=[[3, 3]], move_name=board.MOVE_PLACE_AND_FOLLOW)

ftmoves=board.follow_through(game, 6, 2)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/16.png", checkmarks=[[6, 2]], move_name=board.MOVE_PLACE_AND_FOLLOW)

ftmoves=board.follow_through(game, 5, 7)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/17.png", checkmarks=[[5, 7]], move_name=board.MOVE_PLACE_AND_FOLLOW)

ftmoves=board.follow_through(game, 4, 5)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/18.png", checkmarks=[[4, 5]], move_name=board.MOVE_PLACE_AND_FOLLOW)

ftmoves=board.follow_through(game, 2, 6)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/19.png", checkmarks=[[2, 6]], move_name=board.MOVE_PLACE_AND_FOLLOW)

ftmoves=board.follow_through(game, 1, 9)
game=board.apply_moves(game, ftmoves)
board.draw(game, output=f"{IMG_PATH}/20.png", checkmarks=[[1, 9]], move_name=board.MOVE_PLACE_AND_FOLLOW)
