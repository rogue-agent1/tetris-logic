from tetris_logic import TetrisBoard, PIECES
b = TetrisBoard()
b.spawn("I")
assert b.current is not None
assert not b.game_over
b.move(1, 0)
b.move(-1, 0)
b.rotate()
b.drop()
assert b.current is None  # locked
d = b.display()
assert "Score" in d
print("Tetris logic tests passed")