# （喵星人 LHX 和 WD 同心协力击退了汪星人的入侵，不幸的是，汪星人撤退之前给它们制造了一片幻象迷宫。）
#
# WD：呜呜，肿么办啊……
#
# LHX：momo...我们一定能走出去的！
#
# WD：嗯，+U+U！
#
# 题目描述
# 幻象迷宫可以认为是无限大的，不过它由若干个 N×M 的矩阵重复组成。矩阵中有的地方是道路，用 . 表示；有的地方是墙，用 # 表示。LHX 和 WD 所在的位置用 S 表示。也就是对于迷宫中的一个点(x,y)，如果 (xmodn,ymodm) 是 . 或者 S，那么这个地方是道路；如果 (xmodn,ymodm) 是#，那么这个地方是墙。LHX 和 WD 可以向上下左右四个方向移动，当然不能移动到墙上。
#
# 请你告诉 LHX 和 WD，它们能否走出幻象迷宫（如果它们能走到距离起点无限远处，就认为能走出去）。如果不能的话，LHX 就只好启动城堡的毁灭程序了……当然不到万不得已，他不想这么做。
#
# 输入格式
# 输入包含多组数据。
#
# 每组数据的第一行是两个整数 N,M。
#
# 接下来是一个 N×M 的字符矩阵，表示迷宫里 (0,0) 到 (n−1,m−1) 这个矩阵单元。
#
# 输出格式
# 对于每组数据，输出一个字符串，Yes 或者 No。
#
# 输入输出样例
# 输入 #1复制
#
# 5 4
# ##.#
# ##S#
# #..#
# #.##
# #..#
# 5 4
# ##.#
# ##S#
# #..#
# ..#.
# #.##
# 输出 #1复制
#
# Yes
# No
#
# 说明/提示
# 对于 30% 的数据，1≤N,M≤20；
# 对于 50% 的数据，1≤N,M≤100；
# 对于 100% 的数据，1≤N,M≤1500，每个测试点不超过 10 组数据。

from typing import List, Tuple
from heapq import *
from math import *
from collections import defaultdict, deque


# 注释掉的代码，会MLE
# 主要在grid和vis的内存太大

# def solve(grid):
#
#     x0 = y0 = -1
#     for i in range(r):
#         for j in range(c):
#             if grid[i][j] == 'S':
#                 x0, y0 = i, j
#                 break
#         if x0 != -1:
#             break
#
#     ans = 0
#     def bfs(x0, y0, lx0, ly0):
#         # print(x, y, lx, ly)
#         # print(vis[x][y])
#         nonlocal ans
#         dq = deque([[x0, y0, lx0, ly0]])
#         vis = [[[0] * 3 for _ in range(c)] for _ in range(r)]
#         vis[x0][y0][0] = 1
#         vis[x0][y0][1] = lx0
#         vis[x0][y0][2] = ly0
#         while dq:
#             x, y, lx, ly = dq.popleft()
#             # print(x, y, lx, ly)
#
#             dir = [[-1, 0], [1, 0], [0, -1], [0, 1]]
#             for dx, dy in dir:
#                 u, v = (x + dx) % r, (y + dy) % c
#                 lu, lv = lx + dx, ly + dy
#                 if 0 <= u < r and 0 <= v < c and grid[u][v] != '#':
#                     if vis[u][v][0] == 0:
#                         vis[u][v] = [1, lu, lv]
#                         dq.append([u, v, lu, lv])
#                     elif vis[u][v][1] != lu or vis[u][v][2] != lv:
#                         ans = 1
#                         del vis
#                         return
#         del vis
#
#     bfs(x0, y0, x0, y0)
#     if ans:
#         print('Yes')
#     else:
#         print('No')
#
#
# while True:
#     try:
#         r, c = list(map(int, input().split()))
#
#         grid = [[0] * c for _ in range(r)]
#
#         ii = 0
#         while ii < r:
#             row = input()
#             if len(row.strip()) == 0:
#                 continue
#
#             for j in range(c):
#                 grid[ii][j] = row[j]
#             ii += 1
#         solve(grid)
#
#     except Exception:
#         break




from collections import deque
from array import array

def solve(grid):
    x0 = y0 = -1
    for i in range(r):
        for j in range(c):
            if grid[i][j] == 'S':
                x0, y0 = i, j
                break
        if x0 != -1:
            break

    ans = 0

    def bfs(x0, y0, lx0, ly0):
        nonlocal ans
        dq = deque([[x0, y0, lx0, ly0]])
        vis = array('h', [0]) * (r * c * 3)
        vis[(x0 * c + y0) * 3] = 1
        vis[(x0 * c + y0) * 3 + 1] = lx0
        vis[(x0 * c + y0) * 3 + 2] = ly0
        while dq:
            x, y, lx, ly = dq.popleft()
            dir = [[-1, 0], [1, 0], [0, -1], [0, 1]]
            for dx, dy in dir:
                u, v = (x + dx) % r, (y + dy) % c  # 取模后的坐标
                lu, lv = lx + dx, ly + dy   # 原始坐标
                if 0 <= u < r and 0 <= v < c and grid[u][v] != '#':
                    base = (u * c + v) * 3
                    if vis[base] == 0:
                        vis[base] = 1
                        vis[base + 1] = lu
                        vis[base + 2] = lv
                        dq.append([u, v, lu, lv])
                    elif vis[base + 1] != lu or vis[base + 2] != lv:
                        # 当发现达到一个取模后坐标相同，但原始坐标不同的状态，标准到达了相邻grid的同一个位置了
                        ans = 1
                        return

    bfs(x0, y0, x0, y0)
    if ans:
        print('Yes')
    else:
        print('No')


while True:
    try:
        r, c = list(map(int, input().split()))
        grid = []
        while len(grid) < r:
            row = input()
            if len(row.strip()) == 0:
                continue
            grid.append(row)
        solve(grid)
    except Exception:
        break



