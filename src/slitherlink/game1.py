import board

IMG_PATH="../../images/slitherlink/game1"

EXAMPLE_GAME = """
dn,d2,dn
--,--,--
d1,d2,dn
--,--,--
d0,d2,dn
"""

game=board.create_game_from_string(EXAMPLE_GAME)
board.draw(game, output=f"{IMG_PATH}/1.png" )

moves=[ board.map_move(game, 3, 1, "S", "x"), board.map_move(game, 3, 1, "E", "x") ,
    board.map_move(game, 4, 1, "E", "x"), board.map_move(game, 4, 2, "N", "x")
]
game=board.apply_moves(game, moves, followthrough=False)
board.draw(game, output=f"{IMG_PATH}/2.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_0)

moves=board.build_illegal_path_list(game)
game=board.apply_moves(game, moves)
board.draw(game, output=f"{IMG_PATH}/2x.png", checkmarks=board.strip_moves(moves) , move_name=board.MOVE_ILLEGAL_PATH)
