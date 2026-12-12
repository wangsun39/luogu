# 如果单词 X 的末字母与单词 Y 的首字母相同，则 X 与 Y 可以相连成 X.Y。（注意：X、Y 之间是英文的句号 .）。例如，单词 dog 与单词 gopher，则 dog 与 gopher 可以相连成 dog.gopher。
#
# 另外还有一些例子：
#
# dog.gopher
# gopher.rat
# rat.tiger
# aloha.aloha
# arachnid.dog
# 连接成的词可以与其他单词相连，组成更长的词链，例如：
#
# aloha.arachnid.dog.gopher.rat.tiger
#
# 注意到，. 两边的字母一定是相同的。
#
# 现在给你一些单词，请你找到字典序最小的词链，使得每个单词在词链中出现且仅出现一次。注意，相同的单词若出现了 k 次就需要输出 k 次。
#
# 输入格式
# 第一行是一个正整数 n（1≤n≤1000），代表单词数量。
#
# 接下来共有 n 行，每行是一个由 1 到 20 个小写字母组成的单词。
#
# 输出格式
# 只有一行，表示组成字典序最小的词链，若不存在则只输出三个星号 ***。
#
# 输入输出样例
# 输入 #1复制
#
# 6
# aloha
# arachnid
# dog
# gopher
# rat
# tiger
# 输出 #1复制
#
# aloha.arachnid.dog.gopher.rat.tiger
# 说明/提示
# 对于 40% 的数据，有 n≤10；
# 对于 100% 的数据，有 n≤1000。

import sys
from collections import defaultdict, deque

def hierholzer(graph, start):
    """
    graph: dict, graph[u] = list of v  (有向边 u -> v)
    返回: 顶点序列（按欧拉路径顺序）
    """
    # 复制一份邻接表，避免修改原图
    adj = {u: list(vs) for u, vs in graph.items()}

    stack = [start]
    path = []          # 逆序结果

    while stack:
        u = stack[-1]
        if adj.get(u):
            v, _ = adj[u].pop()      # 取出并删除一条边
            stack.append(v)
        else:
            path.append(stack.pop())  # 无出边，回退

    path.reverse()
    return path

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    words = data[1:1 + n]

    deg = defaultdict(int)
    # words = []
    g = defaultdict(list)
    edges = defaultdict(list)

    start = 'z'
    for i in range(n):
        start = min(start, words[i][0])
        deg[words[i][0]] += 1
        deg[words[i][-1]] -= 1
        g[words[i][0]].append([words[i][-1], words[i]])
        edges[(words[i][0], words[i][-1])].append(words[i])

    odd1 = [x for x, v in deg.items() if v > 0]
    odd2 = [x for x, v in deg.items() if v < 0]

    if len(odd1) or len(odd2):
        if len(odd1) == len(odd2) == 1 and deg[odd1[0]] == -deg[odd2[0]] == 1:
            pass
        else:
            return None

    if len(odd1):
        start = odd1[0]

    for x in g:
        g[x].sort(key=lambda x: x[1], reverse=True)  # 按x字母开头的单词排序相邻的边
        # 因为 hierholzer 最后是倒序输出，所以这里排序要逆序
    for x in edges:
        edges[x].sort(reverse=True)  #


    # print(start)
    # print(words)
    # print(g)

    ans = hierholzer(g, start)

    if len(ans) - 1 != len(words):
        return None

    res = []
    for i in range(len(ans) - 1):
        res.append(edges[(ans[i], ans[i + 1])].pop())
    return res

res = solve()
if res is not None:
    # print(res)
    print('.'.join(res))
else:
    print('***')

# print(hierholzer({'a': ['a', 'b']}, 'a'))


#
# def main():
#     data = sys.stdin.read().split()
#     if not data:
#         return
#     n = int(data[0])
#     words = data[1:1 + n]
#     words.sort()
#
#     vis = [False] * n
#     choose = [""] * (n + 1)
#     found = [False]
#
#     # 度数判定：defaultdict，键为字母字符
#     deg = defaultdict(int)
#     for w in words:
#         deg[w[0]] += 1
#         deg[w[-1]] -= 1
#
#     odd1 = [x for x, v in deg.items() if v > 0]
#     odd2 = [x for x, v in deg.items() if v < 0]
#     # print(odd1,odd2)
#
#     if len(odd1) or len(odd2):
#         if len(odd1) == len(odd2) == 1 and deg[odd1[0]] == -deg[odd2[0]] == 1:
#             pass
#         else:
#             print("***")
#             return
#
#     # 按首字母分组，记录每个字母在 words 中的起始下标（已排序）
#     start_idx = {}
#     for i, w in enumerate(words):
#         if w[0] not in start_idx:
#             start_idx[w[0]] = i
#
#     sys.setrecursionlimit(10000)
#
#     def dfs(last_char, acc):
#         if found[0]:
#             return
#         if acc == n:
#             print(".".join(choose[1:n + 1]))
#             found[0] = True
#             return
#         i = start_idx.get(last_char, -1)
#         if i == -1:
#             return
#         while i < n and words[i][0] == last_char:
#             if not vis[i]:
#                 vis[i] = True
#                 choose[acc + 1] = words[i]
#                 dfs(words[i][-1], acc + 1)
#                 vis[i] = False
#                 if found[0]:
#                     return
#             i += 1
#
#     if len(odd1) == 1:
#         start_char = odd1[0]
#         for i in range(n):
#             if words[i][0] == start_char:
#                 vis[i] = True
#                 choose[1] = words[i]
#                 dfs(words[i][-1], 1)
#                 vis[i] = False
#                 if found[0]:
#                     return
#     else:
#         # 欧拉回路：枚举每个单词作为起点
#         for i in range(n):
#             vis[i] = True
#             choose[1] = words[i]
#             dfs(words[i][-1], 1)
#             vis[i] = False
#             if found[0]:
#                 return
#
#     if not found[0]:
#         print("***")
#
# main()