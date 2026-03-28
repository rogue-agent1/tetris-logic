#!/usr/bin/env python3
"""Tetris game logic (no rendering)."""
import random
SHAPES={
    "I":[(0,0),(0,1),(0,2),(0,3)],"O":[(0,0),(0,1),(1,0),(1,1)],
    "T":[(0,0),(0,1),(0,2),(1,1)],"S":[(0,1),(0,2),(1,0),(1,1)],
    "Z":[(0,0),(0,1),(1,1),(1,2)],"L":[(0,0),(0,1),(0,2),(1,0)],
    "J":[(0,0),(0,1),(0,2),(1,2)]
}
class Tetris:
    def __init__(self,w=10,h=20):
        self.w=w;self.h=h;self.board=[[0]*w for _ in range(h)]
        self.score=0;self.lines=0;self.piece=None;self.px=self.py=0;self.game_over=False
    def spawn(self):
        name=random.choice(list(SHAPES.keys()));self.piece=list(SHAPES[name])
        self.px=self.w//2-1;self.py=0
        if self._collides(): self.game_over=True
    def _collides(self,dx=0,dy=0):
        for r,c in self.piece:
            nr,nc=self.py+r+dy,self.px+c+dx
            if nc<0 or nc>=self.w or nr>=self.h: return True
            if nr>=0 and self.board[nr][nc]: return True
        return False
    def move(self,dx):
        if not self._collides(dx=dx): self.px+=dx
    def drop(self):
        if not self._collides(dy=1): self.py+=1;return True
        self._lock();return False
    def hard_drop(self):
        while not self._collides(dy=1): self.py+=1
        self._lock()
    def rotate(self):
        rotated=[(-c,r) for r,c in self.piece]
        old=self.piece;self.piece=rotated
        if self._collides(): self.piece=old
    def _lock(self):
        for r,c in self.piece:
            nr,nc=self.py+r,self.px+c
            if 0<=nr<self.h: self.board[nr][nc]=1
        cleared=0
        for r in range(self.h-1,-1,-1):
            if all(self.board[r]): del self.board[r];self.board.insert(0,[0]*self.w);cleared+=1
        self.lines+=cleared;self.score+=[0,100,300,500,800][cleared]
        self.spawn()
if __name__=="__main__":
    random.seed(42);t=Tetris()
    t.spawn()
    for _ in range(50):
        if t.game_over: break
        t.hard_drop()
    print(f"Tetris: {t.lines} lines, score={t.score}, game_over={t.game_over}")
    print("Tetris OK")
