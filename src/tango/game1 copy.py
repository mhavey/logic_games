import board

IMG_PATH="../../images/tango/game1"

EXAMPLE_GAME = """
h,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,h,f
f,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,f,h
"""

EXAMPLE_GAME2 = """
h,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,h,f
f,f,h,b,b,b
b,b=b,b=b,b
b,b,b,b,f,h
"""

EXAMPLE_GAME3 = """
h,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,h,f
f,f,h,b,b,h
b,b=b,b=b,b
b,b,b,b,f,h
"""

EXAMPLE_GAME3x = """
h,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,h,f
f,f,h,h,h,f
b,b=b,b=b,b
b,b,b,b,f,h
"""

EXAMPLE_GAME4 = """
h,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,h,f
f,f,h,b,b,h
b,b=b,b=b,f
b,b,b,b,f,h
"""

EXAMPLE_GAME5 = """
h,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,h,f
f,f,h,b,b,h
b,b=b,h=h,f
b,b,b,b,f,h
"""

EXAMPLE_GAME6 = """
h,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,h,f
f,f,h,b,b,h
b,f=f,h=h,f
b,b,b,b,f,h
"""

EXAMPLE_GAME7 = """
h,f,b,b,b,b
b,b=b,b=b,b
b,b,b,b,h,f
f,f,h,b,b,h
h,f=f,h=h,f
b,b,b,b,f,h
"""

EXAMPLE_GAME8 = """
h,f,b,b,b,b
b,b=b,b=b,b
b,h,b,b,h,f
f,f,h,b,b,h
h,f=f,h=h,f
b,h,b,b,f,h
"""

EXAMPLE_GAME9 = """
h,f,b,b,b,b
b,b=b,b=b,b
b,h,b,b,h,f
f,f,h,b,f,h
h,f=f,h=h,f
b,h,b,b,f,h
"""

EXAMPLE_GAME10 = """
h,f,b,b,b,b
b,h=b,b=b,b
b,h,b,b,h,f
f,f,h,b,f,h
h,f=f,h=h,f
b,h,b,b,f,h
"""

EXAMPLE_GAME11 = """
h,f,b,b,b,b
b,h=h,b=b,b
b,h,b,b,h,f
f,f,h,b,f,h
h,f=f,h=h,f
b,h,b,b,f,h
"""

EXAMPLE_GAME12= """
h,f,b,b,b,b
b,h=h,f=f,b
b,h,b,b,h,f
f,f,h,b,f,h
h,f=f,h=h,f
b,h,b,b,f,h
"""

EXAMPLE_GAME13= """
h,f,b,b,b,b
f,h=h,f=f,b
b,h,b,b,h,f
f,f,h,b,f,h
h,f=f,h=h,f
b,h,b,b,f,h
"""

EXAMPLE_GAME14= """
h,f,b,b,b,b
f,h=h,f=f,h
b,h,b,b,h,f
f,f,h,b,f,h
h,f=f,h=h,f
b,h,b,b,f,h
"""

EXAMPLE_GAME15= """
h,f,b,b,b,b
f,h=h,f=f,h
h,h,f,b,h,f
f,f,h,b,f,h
h,f=f,h=h,f
b,h,b,b,f,h
"""

EXAMPLE_GAME16= """
h,f,b,b,h,f
f,h=h,f=f,h
h,h,f,b,h,f
f,f,h,b,f,h
h,f=f,h=h,f
f,h,b,b,f,h
"""

EXAMPLE_GAME17= """
h,f,b,b,h,f
f,h=h,f=f,h
h,h,f,f,h,f
f,f,h,h,f,h
h,f=f,h=h,f
f,h,b,b,f,h
"""

EXAMPLE_GAME18= """
h,f,b,h,h,f
f,h=h,f=f,h
h,h,f,f,h,f
f,f,h,h,f,h
h,f=f,h=h,f
f,h,b,f,f,h
"""

EXAMPLE_GAME19= """
h,f,f,h,h,f
f,h=h,f=f,h
h,h,f,f,h,f
f,f,h,h,f,h
h,f=f,h=h,f
f,h,h,f,f,h
"""

board.draw(EXAMPLE_GAME, output=f"{IMG_PATH}/1.png" )
board.draw(EXAMPLE_GAME2, output=f"{IMG_PATH}/2.png", checkmarks=[ [4, 3] ] , move_name=board.MOVE_BLOCK_TREY)
board.draw(EXAMPLE_GAME3, output=f"{IMG_PATH}/3.png", checkmarks=[ [4, 6] ], move_name=board.MOVE_END_COLOR )
board.draw(EXAMPLE_GAME3x, output=f"{IMG_PATH}/3x.png", errors=[ [4, 6] ], move_name="End color results in trey" )
board.draw(EXAMPLE_GAME4, output=f"{IMG_PATH}/4.png", checkmarks=[ [5, 6] ],  move_name=board.MOVE_SPLIT_TREY)
board.draw(EXAMPLE_GAME5, output=f"{IMG_PATH}/5.png", checkmarks=[ [5, 4], [5, 5] ], move_name=board.MOVE_EQUALS )
board.draw(EXAMPLE_GAME6, output=f"{IMG_PATH}/6.png", checkmarks=[ [5, 2], [5, 3] ], move_name=board.MOVE_EQUALS )
board.draw(EXAMPLE_GAME7, output=f"{IMG_PATH}/7.png", checkmarks=[ [5, 1] ],  move_name=board.MOVE_BALANCE )
board.draw(EXAMPLE_GAME8, output=f"{IMG_PATH}/8.png", checkmarks=[ [3, 2], [6, 2] ], move_name=board.MOVE_BLOCK_TREY)
board.draw(EXAMPLE_GAME9, output=f"{IMG_PATH}/9.png", checkmarks=[ [4, 5] ],   move_name=board.MOVE_SPLIT_TREY)
board.draw(EXAMPLE_GAME10, output=f"{IMG_PATH}/10.png", checkmarks=[ [2, 2] ],   move_name=board.MOVE_BALANCE )
board.draw(EXAMPLE_GAME11, output=f"{IMG_PATH}/11.png", checkmarks=[ [2, 3] ], move_name=board.MOVE_EQUALS )
board.draw(EXAMPLE_GAME12, output=f"{IMG_PATH}/12.png", checkmarks=[ [2, 4], [2, 5] ] ,move_name=board.MOVE_EQUALS )
board.draw(EXAMPLE_GAME13, output=f"{IMG_PATH}/13.png", checkmarks=[ [2, 1] ] , move_name=board.MOVE_BLOCK_TREY)
board.draw(EXAMPLE_GAME14, output=f"{IMG_PATH}/14.png", checkmarks=[ [2, 6] ],  move_name=board.MOVE_BLOCK_TREY)
board.draw(EXAMPLE_GAME15, output=f"{IMG_PATH}/15.png", checkmarks=[ [3, 1], [3, 3] ],   move_name=board.MOVE_SPLIT_TREY)
board.draw(EXAMPLE_GAME16, output=f"{IMG_PATH}/16.png", checkmarks=[ [1, 5], [1, 6], [6, 1] ],  move_name=board.MOVE_BALANCE )
board.draw(EXAMPLE_GAME17, output=f"{IMG_PATH}/17.png", checkmarks=[ [3, 4], [4, 4] ],  move_name=board.MOVE_BALANCE )
board.draw(EXAMPLE_GAME18, output=f"{IMG_PATH}/18.png", checkmarks=[ [1, 4], [6, 4] ],  move_name=board.MOVE_BLOCK_TREY)
board.draw(EXAMPLE_GAME19, output=f"{IMG_PATH}/19.png", checkmarks=[ [1, 3], [6, 3] ],  move_name=board.MOVE_BLOCK_TREY)


