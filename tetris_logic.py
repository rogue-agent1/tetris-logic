#!/usr/bin/env python3
"""Tetris game logic. Zero dependencies."""
import random, sys

PIECES = {
    "I": [(0,0),(0,1),(0,2),(0,3)],
    "O": [(0,0),(0,1),(1,0),(1,1)],
    "T": [(0,0),(0,1),(0,2),(1,1)],
    "S": [(0,1),(0,2),(1,0),(1,1)],
    "Z": [(0,0),(0,1),(1,1),(1,2)],
    "L": [(0,0),(0,1),(0,2),(1,0)],
    "J": [(0,0),(0,1),(0,2),(1,2)],
}

class TetrisBoard:
    def __init__(self, width=10, height=20):
        self.w, self.h = width, height
        self.grid = [[0]*width for _ in range(height)]
        self.score = 0; self.lines = 0; self.level = 1
        self.current = None; self.cx = 0; self.cy = 0
        self.game_over = False

    def spawn(self, piece_type=None):
        if piece_type is None: piece_type = random.choice(list(PIECES.keys()))
        self.current = list(PIECES[piece_type])
        self.cx = self.w // 2 - 1; self.cy = 0
        if not self._fits(self.current, self.cx, self.cy):
            self.game_over = True
        return piece_type

    def _fits(self, cells, cx, cy):
        for dr,dc in cells:
            r, c = cy+dr, cx+dc
            if r<0 or r>=self.h or c<0 or c>=self.w: return False
            if self.grid[r][c]: return False
        return True

    def move(self, dx, dy):
        if self._fits(self.current, self.cx+dx, self.cy+dy):
            self.cx += dx; self.cy += dy; return True
        if dy > 0: self._lock()
        return False

    def rotate(self):
        rotated = [(-dc, dr) for dr,dc in self.current]
        min_r = min(r for r,c in rotated); min_c = min(c for r,c in rotated)
        rotated = [(r-min_r, c-min_c) for r,c in rotated]
        if self._fits(rotated, self.cx, self.cy):
            self.current = rotated; return True
        return False

    def drop(self):
        while self.move(0, 1): pass

    def _lock(self):
        for dr,dc in self.current:
            r, c = self.cy+dr, self.cx+dc
            if 0<=r<self.h and 0<=c<self.w:
                self.grid[r][c] = 1
        cleared = self._clear_lines()
        self.lines += cleared
        self.score += [0, 100, 300, 500, 800][min(cleared, 4)] * self.level
        self.level = self.lines // 10 + 1
        self.current = None

    def _clear_lines(self):
        cleared = 0
        new_grid = [row for row in self.grid if not all(row)]
        cleared = self.h - len(new_grid)
        while len(new_grid) < self.h:
            new_grid.insert(0, [0]*self.w)
        self.grid = new_grid
        return cleared

    def display(self):
        temp = [row[:] for row in self.grid]
        if self.current:
            for dr,dc in self.current:
                r, c = self.cy+dr, self.cx+dc
                if 0<=r<self.h and 0<=c<self.w: temp[r][c] = 2
        lines = []
        for row in temp:
            lines.append("|" + "".join("█" if c==1 else "▒" if c==2 else " " for c in row) + "|")
        lines.append("+" + "-"*self.w + "+")
        lines.append(f"Score: {self.score} Lines: {self.lines} Level: {self.level}")
        return "\n".join(lines)

if __name__ == "__main__":
    b = TetrisBoard()
    for _ in range(5):
        b.spawn()
        b.drop()
    print(b.display())
