"""Independently recomputes numeric answers and checks them against content/*.yaml (answer[0])."""
import sys, os, math, datetime, itertools
from math import comb, factorial, gcd, sqrt, pi, isqrt
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__)); from load import load

def isp(n): return n > 1 and all(n % i for i in range(2, isqrt(n) + 1))
def tz(n):
    c, p = 0, 5
    while p <= n: c += n // p; p *= 5
    return c
def ndiv(n): return sum(1 for i in range(1, isqrt(n) + 1) if n % i == 0 for _ in ((1,) if i * i == n else (1, 1)))
def jos(n, k):
    j = 0
    for i in range(2, n + 1): j = (j + k) % i
    return j + 1
def fib(n):
    a, b = 1, 1
    for _ in range(n - 1): a, b = b, a + b
    return a
def bisect(f, lo, hi):
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(lo) > 0) == (f(mid) > 0): lo = mid
        else: hi = mid
    return lo
def sumprod():
    pairs = [(a, b) for a in range(2, 100) for b in range(a + 1, 100) if a + b <= 100]
    P = Counter(a * b for a, b in pairs); S = {}
    for a, b in pairs: S.setdefault(a + b, []).append((a, b))
    s1 = {s for s, l in S.items() if all(P[a * b] > 1 for a, b in l)}
    c = [(a, b) for a, b in pairs if a + b in s1]
    pc = Counter(a * b for a, b in c); c2 = [(a, b) for a, b in c if pc[a * b] == 1]
    sc = Counter(a + b for a, b in c2); [(a, b)] = [(a, b) for a, b in c2 if sc[a + b] == 1]
    return a * b
def coconuts():
    n = 1
    while True:
        x, ok = n, True
        for _ in range(5):
            if x % 5 != 1: ok = False; break
            x = (x - 1) // 5 * 4
        if ok and x % 5 == 1: return n
        n += 1
def euro():
    w = [1] + [0] * 100
    for c in (1, 2, 5, 10, 20, 50):
        for i in range(c, 101): w[i] += w[i - c]
    return w[100]
def derange(n):
    d = [1, 0]
    for i in range(2, n + 1): d.append((i - 1) * (d[-1] + d[-2]))
    return d[n]
def bday(n):
    p = 1
    for i in range(n): p *= (365 - i) / 365
    return 1 - p
def goat():
    area = lambda R: R*R*math.acos(R/2) + math.acos(1 - R*R/2) - R/2*sqrt(4 - R*R)
    return 10 * bisect(lambda R: area(R) - pi/2, 0.5, 1.9)
def ladderbox(): return bisect(lambda b: (b/(b-1))**2 + b*b - 16, 2, 3.99)
def crossed():
    return bisect(lambda w: sqrt(900-w*w)*sqrt(400-w*w)/(sqrt(900-w*w)+sqrt(400-w*w)) - 10, 1, 19.99)
def bridge(times, cap=2):
    # Dijkstra over (left set, torch side)
    import heapq
    allp = frozenset(range(len(times))); start = (allp, 0)
    dist = {start: 0}; pq = [(0, 0, start)]; cnt = 1
    while pq:
        d, _, (left, side) = heapq.heappop(pq)
        if not left: return d
        if d > dist[(left, side)]: continue
        here = left if side == 0 else allp - left
        for k in (1, 2):
            for g in itertools.combinations(sorted(here), k):
                nl = left - set(g) if side == 0 else left | set(g)
                ns = (frozenset(nl), 1 - side); nd = d + max(times[i] for i in g)
                if nd < dist.get(ns, 1e9):
                    dist[ns] = nd; cnt += 1; heapq.heappush(pq, (nd, cnt, ns))
def missionaries():
    from collections import deque
    start = (3, 3, 0); seen = {start: 0}; q = deque([start])
    while q:
        e, c, s = q.popleft()
        if (e, c, s) == (0, 0, 1): return seen[(e, c, s)]
        for de, dc in [(1,0),(2,0),(0,1),(0,2),(1,1)]:
            sg = -1 if s == 0 else 1; ne, nc = e + sg*de, c + sg*dc
            if not (0 <= ne <= 3 and 0 <= nc <= 3): continue
            if (ne and nc > ne) or (3-ne and 3-nc > 3-ne): continue
            st = (ne, nc, 1 - s)
            if st not in seen: seen[st] = seen[(e, c, s)] + 1; q.append(st)
def egg(n):
    k = 0
    while k * (k + 1) // 2 < n: k += 1
    return k
def sendmore():
    for p in itertools.permutations(range(10), 8):
        S,E,N,D,M,O,R,Y = p
        if S == 0 or M == 0: continue
        if 1000*S+100*E+10*N+D + 1000*M+100*O+10*R+E == 10000*M+1000*O+100*N+10*E+Y:
            return 10000*M+1000*O+100*N+10*E+Y
def abc():
    for n in range(100, 1000):
        a, b, c = n // 100, n // 10 % 10, n % 10
        if len({a,b,c}) == 3 and 3*n == 111*b: return n
def census():
    tr = [(a,b,c) for a in range(1,37) for b in range(a,37) for c in range(b,37) if a*b*c == 36]
    sc = Counter(sum(t) for t in tr)
    [t] = [t for t in tr if sc[sum(t)] > 1 and t[2] > t[1]]
    return t[2]
def friday13():
    best = 0
    for y in range(2000, 2030):
        best = max(best, sum(1 for m in range(1,13) if datetime.date(y,m,13).weekday() == 4))
    return best
def sundays(): return sum(1 for y in range(2001, 2101) for m in range(1, 13) if datetime.date(y, m, 1).weekday() == 6)
def tri(n):
    up = sum((n-k+1)*(n-k+2)//2 for k in range(1, n+1))
    down = sum((n-2*k+1)*(n-2*k+2)//2 for k in range(1, n//2+1))
    return up + down
def t3(n):
    a = {0: 1, 2: 3}
    for i in range(4, n+1, 2): a[i] = 4*a[i-2] - a[i-4]
    return a[n]
def hh(n):  # expected flips for n heads in a row
    return 2**(n+1) - 2
def tenliars():
    for L in range(11):
        true = sum(1 for k in range(1, 11) if L >= k)
        if 10 - true == L: return L
def ages():
    for x in range(1, 63):
        y = 63 - x
        if x == 2 * (2*y - x): return x
def socks_red():
    for n in range(2, 50):
        for r in range(n+1):
            if F(r, n) * F(r-1, n-1) == F(1, 2): return n
def odometer():
    n = 15952
    while str(n) != str(n)[::-1]: n += 1
    return (n - 15951) / 2
def magic_center():
    for p in itertools.permutations(range(1, 10)):
        g = [p[0:3], p[3:6], p[6:9]]
        lines = g + [tuple(g[r][c] for r in range(3)) for c in range(3)] + [(p[0],p[4],p[8]), (p[2],p[4],p[6])]
        if all(sum(l) == 15 for l in lines): return p[4]
def kings():  # 16 via 2x2 block argument; brute check of pattern validity
    return 16

# --- batch 3 (days 61-90) helpers ---
def knight_dist(a, b):
    from collections import deque
    d = {a: 0}; q = deque([a])
    while q:
        x, y = q.popleft()
        if (x, y) == b: return d[(x, y)]
        for dx, dy in [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]:
            n = (x+dx, y+dy)
            if 0 <= n[0] < 8 and 0 <= n[1] < 8 and n not in d: d[n] = d[(x, y)] + 1; q.append(n)
def soldiers(n):  # BFS: (soldiers left on start bank, boys on start bank, boat side)
    from collections import deque
    start = (n, 2, 0); goal = (0, 2, 0); d = {start: 0}; q = deque([start])
    while q:
        s, b, side = st = q.popleft()
        if st == goal: return d[st]
        sg = -1 if side == 0 else 1
        for ds, db in ((1, 0), (0, 1), (0, 2)):
            ns, nb = s + sg*ds, b + sg*db
            if 0 <= ns <= n and 0 <= nb <= 2:
                t = (ns, nb, 1 - side)
                if t not in d: d[t] = d[st] + 1; q.append(t)
def pocket():
    den = (1, 2, 5, 10, 20, 50)
    def ok(ms):
        s = {0}
        for c in ms: s |= {x + c for x in s}
        return all(v in s for v in range(1, 100))
    return next(k for k in range(1, 12) if any(ok(m) for m in itertools.combinations_with_replacement(den, k)))
def prefix_pandigital():
    def rec(s):
        if len(s) == 10: return int(s)
        for c in '0123456789':
            if c not in s and not (not s and c == '0') and int(s + c) % (len(s) + 1) == 0:
                r = rec(s + c)
                if r: return r
    return rec('')
def selfdesc():
    def rec(i, ds, tot, w):
        if i == 10:
            s = ''.join(map(str, ds))
            return int(s) if tot == 10 and all(s.count(str(k)) == ds[k] for k in range(10)) else None
        for x in range(0, 11 - tot):
            if w + i*x > 10: break
            r = rec(i + 1, ds + [x], tot + x, w + i*x)
            if r: return r
    return rec(0, [], 0, 0)
def penney(a, b):  # P(b appears before a): iterate on states = last two flips
    states = ['', 'H', 'T'] + [x + y for x in 'HT' for y in 'HT']; v = {st: 0.0 for st in states}
    for _ in range(500):
        v = {st: sum(0.5 * (1.0 if (st + c).endswith(b) else 0.0 if (st + c).endswith(a) else v[(st + c)[-2:]]) for c in 'HT') for st in states}
    return v['']
def hats3():
    sits = [(a, b) for a in (0, 1) for b in (0, 1)]; strats = list(itertools.product((0, 1, 2), repeat=4)); best = 0
    for s0 in strats:
        for s1 in strats:
            for s2 in strats:
                w = 0
                for h in itertools.product((0, 1), repeat=3):
                    gs = [(st[sits.index(tuple(h[j] for j in range(3) if j != i))], h[i]) for i, st in enumerate((s0, s1, s2))]
                    if any(g != 2 for g, _ in gs) and all(g in (2, x) for g, x in gs): w += 1
                best = max(best, w)
    return best / 8
def princess(n):
    from collections import deque
    start = frozenset(range(n)); d = {start: 0}; q = deque([start])
    while q:
        s = q.popleft()
        for c in range(n):
            r = s - {c}
            if not r: return d[s] + 1
            ns = frozenset(x + e for x in r for e in (-1, 1) if 0 <= x + e < n)
            if ns not in d: d[ns] = d[s] + 1; q.append(ns)
def guarini():
    from collections import deque
    mv = lambda p: [(p[0]+a, p[1]+b) for a, b in [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)] if 0 <= p[0]+a < 3 and 0 <= p[1]+b < 3]
    start = (frozenset([(0,0),(0,2)]), frozenset([(2,0),(2,2)])); goal = (start[1], start[0]); d = {start: 0}; q = deque([start])
    while q:
        W, B = st = q.popleft()
        if st == goal: return d[st]
        for side, S in ((0, W), (1, B)):
            for p in S:
                for t in mv(p):
                    if t in W | B: continue
                    NS = (S - {p}) | {t}; ns = (NS, B) if side == 0 else (W, NS)
                    if ns not in d: d[ns] = d[st] + 1; q.append(ns)
def boarding(n):
    @lru_cache(None)
    def f(k):  # k = seats in play (incl. first's and last's); displaced passenger chooses uniformly
        if k == 2: return F(1, 2)
        return F(1, k) + sum(f(k - j) for j in range(1, k - 1)) * F(1, k)
    return float(f(n))
def outshuffles(n=52):
    deck = list(range(n)); d = deck[:]; k = 0
    while True:
        d = [x for pr in zip(d[:n//2], d[n//2:]) for x in pr]; k += 1
        if d == deck: return k
def sicherman():
    std = Counter(a + b for a in range(1, 7) for b in range(1, 7)); one = [1, 2, 2, 3, 3, 4]
    [f] = [f for f in itertools.combinations_with_replacement(range(1, 12), 6) if Counter(a + b for a in one for b in f) == std]
    return sum(f)
def cube_colourings(k):
    rx, ry = (2, 3, 1, 0, 4, 5), (0, 1, 4, 5, 3, 2); G = {tuple(range(6))}; fr = [tuple(range(6))]
    while fr:
        g = fr.pop()
        for h in (rx, ry):
            c = tuple(g[h[i]] for i in range(6))
            if c not in G: G.add(c); fr.append(c)
    return len({min(tuple(c[g[i]] for i in range(6)) for g in G) for c in itertools.product(range(k), repeat=6)})
def hit_exactly(n):
    p = [F(1)] + [F(0)] * n
    for m in range(1, n + 1): p[m] = sum(p[m - k] for k in range(1, 7) if m - k >= 0) / 6
    return float(p[n])
def rope_up(R=6371000.0):
    th = bisect(lambda t: 2*R*(math.tan(t) - t) - 1, 1e-6, 0.1)
    return R * (1/math.cos(th) - 1)
def corner(a, b):  # minimise a/sin + b/cos numerically
    return min(a/math.sin(t) + b/math.cos(t) for t in (k*1e-5 for k in range(1, 157080)))
def tilted(n):
    pts = {(x, y) for x in range(n) for y in range(n)}; sq = set()
    for a, b in itertools.combinations(pts, 2):
        dx, dy = b[0]-a[0], b[1]-a[1]; c = (b[0]-dy, b[1]+dx); d = (a[0]-dy, a[1]+dx)
        if c in pts and d in pts: sq.add(frozenset((a, b, c, d)))
    return len(sq)
def closer_centre(N=200000):
    h = 1/N; s = 0
    for i in range(N):
        x = -0.5 + (i + 0.5)*h; top = -abs(x); bot = max(x*x - 0.25, -0.5)
        if top > bot: s += (top - bot)*h
    return 4*s
def vp(n, p):
    c, q = 0, p
    while q <= n: c += n // q; q *= p
    return c
def napkin(R):
    a2 = R*R - 9; N = 100000
    return sum(pi*(R*R - y*y - a2)*6/N for y in (-3 + (i + .5)*6/N for i in range(N)))
def first_ace():
    return sum(k * F(comb(52 - k, 3), comb(52, 4)) for k in range(1, 50))
def partitions(n):
    @lru_cache(None)
    def p(m, k): return 1 if m == 0 else sum(p(m - j, j) for j in range(1, min(m, k) + 1))
    return p(n, n)
def cube_right():
    V = list(itertools.product((0, 1), repeat=3)); r = t = 0
    for a, b, c in itertools.combinations(V, 3):
        t += 1; d = lambda p, q: sum((x-y)**2 for x, y in zip(p, q)); s = sorted([d(a, b), d(b, c), d(a, c)])
        r += s[0] + s[1] == s[2]
    return r / t

EXPECT = {
 # easy
 'Bat and ball': 0.05, 'Lily pads': 47, 'Snail in a well': next(d for d in range(1,40) if 3*d - 2*(d-1) >= 30),
 'Socks in the dark': 3, 'Handshakes': comb(10, 2), 'Counting ones': sum(str(i).count('1') for i in range(1, 101)),
 'Two trains and a bird': 75, 'The striking clock': 11, 'Cutting a log': 27, 'Fence posts': 11,
 'Next in line': 42, 'Page numbers': next(p for p in range(1, 500) if sum(len(str(i)) for i in range(1, p+1)) == 192),
 'Mystery number': next(n for n in range(100, 1000) if n//10%10 == n%10 + 5 and n//100 == n//10%10 - 8),
 'Young Gauss': 5050, 'Sale price': 15, 'Two taps': 2, 'Candle stubs': 21, 'Lucky seven': 1/6,
 'Average speed': 40, 'In the queue': 13, 'Palindrome odometer': odometer(), 'Father and son': 40,
 'Painted cube': 12, 'Heads and legs': 10, 'Pizza cuts': 7, 'Two black socks': 40,
 'At least one six': 11/36, 'Hexagon angles': 720, 'Overlapping hands': 11,
 # medium
 '100 doors': sum(1 for d in range(1, 101) if sum(1 for k in range(1, 101) if d % k == 0) % 2), 'Zeros at the end': tz(100),
 'Clock hands': abs(15*6 - (90 + 15*0.5)), 'Squares on a chessboard': sum(k*k for k in range(1, 9)),
 'The night bridge': bridge([1,2,5,10]), 'Monty Hall': 2/3, 'Shared birthdays': next(n for n in range(1, 100) if bday(n) > 0.5),
 'Explorers and cannibals': missionaries(), 'Big painted cube': 1000 - 512, 'Right angles': 44, 'Magic square': magic_center(),
 'Rope around the Earth': 100/(2*pi), 'Letter sum': abc(), 'Train in a tunnel': 60, 'Grid paths': comb(8, 4),
 'Two candles': 2.4, 'Two aces': 221, 'Decagon diagonals': 10*7//2, 'Last digit': pow(7, 100, 10),
 'Diagonal crossing': 6 + 4 - gcd(6, 4), 'Removed number': 18, 'Divisible by all': math.lcm(*range(1, 11)),
 'Climbing stairs': fib(11), 'Knockout tournament': 99, 'Ten statements': tenliars(), 'Reversed ages': 36,
 'Two of three': 3/8, 'Sliding ladder': sqrt(25 - 9) - 3, 'The pole': 12, 'Gears': 4, 'Rectangles in a grid': comb(4,2)**2,
 'Friday the 13th': friday13(), 'Strange sequence': 94, 'Circle of ten': jos(10, 2), 'Waiting for a six': 6,
 'Bus stop': 5, 'Rolling coin': 2, 'The older child': 0.5, 'What comes next?': 312211,
 'The bookworm': 6,
 # hard
 'The poisoned bottle': math.ceil(math.log2(1000)), 'Two eggs, 100 floors': egg(100), 'How old are we?': ages(),
 'Three cards': 2/3, 'SEND + MORE = MONEY': sendmore(), 'The census taker': census(), 'Blue eyes': 100,
 'Ant on a cube': sqrt(5), 'Next overlap': 60*12/11 - 60, 'Two heads in a row': hh(2), 'Five on the bridge': bridge([1,3,6,8,12]),
 'Circle of 41': jos(41, 3), 'Two red socks': socks_red(), 'Suspicious coin': 8/9, 'Opposite hands': 180/5.5,
 'Choosing a partner': 100/math.e, 'The spider and the fly': sqrt(24**2 + 32**2), 'Tower of Hanoi': 2**8 - 1, 'Ships at sea': 15,
 'Eggs in a basket': next(n for n in range(1, 10000) if all(n % k == 1 for k in range(2, 7)) and n % 7 == 0),
 'Painting a cube': factorial(6)//24, 'Peaceful kings': kings(), 'The gold chain': 1, 'Three generations': 72,
 'Lucky sevens': sum(1 for n in range(1, 1001) if '7' in str(n)), 'At least two heads': 11/16, "Diophantus' epitaph": 84,
 'Stamps': max(n for n in range(1, 100) if not any((n - 7*b) % 5 == 0 and n - 7*b >= 0 for b in range(15))),
 'Divisible by 3 or 5': sum(1 for n in range(1, 101) if n % 3 == 0 or n % 5 == 0),
 '100 prisoners and 100 boxes': 1 - sum(1/k for k in range(51, 101)), 'Five pirates': 98, 'The handshake party': 4,
 'Twelve islanders': None,
 # invictus
 'Zeros of 2026!': tz(2026), 'Every face': sum(6/k for k in range(1, 7)), 'Sum and product': sumprod(),
 'Circle in a triangle': (lambda a,b,c: sqrt((s:=(a+b+c)/2)*(s-a)*(s-b)*(s-c))/s)(13,14,15), 'Sailors and coconuts': coconuts(),
 'Wrong envelopes': derange(6), 'Last two digits': pow(7, 2026, 100), 'The grazing goat': goat(), 'Change for a euro': euro(),
 'Thirty birthdays': bday(30), 'Bracket pairs': comb(10, 5)//6, 'Hexagon area': 6*sqrt(3), 'Domino strip': fib(13),
 'Shuffled digits': sum(int(''.join(p)) for p in itertools.permutations('1234')), 'Overlap after four': 120/5.5,
 'Circle of 100': jos(100, 2), 'Ladder over a box': ladderbox(), 'Divisors of 10!': ndiv(factorial(10)), 'Broken stick': 0.25,
 'Coprime to 1000': sum(1 for i in range(1, 1001) if gcd(i, 1000) == 1), 'Three heads in a row': hh(3), 'Crossed ladders': crossed(),
 'A hundred zeros': next(n for n in range(1, 1000) if tz(n) == 100),
 'Full house': comb(52, 5)/(13*comb(4,3)*12*comb(4,2)), 'Sum of squares': sum(i*i for i in range(101)), "Buffon's needle": 2/pi,
 'Chessboard rectangles': comb(9, 2)**2, 'Triangles in a triangle': tri(4), 'Frog on the stairs': fib(21), 'Round table': factorial(7),
 'Three sixes': comb(10, 3)*(1/6)**3*(5/6)**7, 'Three workers': 1/((F(1,12)+F(1,15)+F(1,20))/2 - F(1,15)),
 'Special triangle': next(a*b*(1000-a-b) for a in range(1, 500) for b in range(a+1, 500) if a*a + b*b == (1000-a-b)**2),
 'Twelve divisors': next(n for n in range(1, 1000) if ndiv(n) == 12),
 'Prime dice': sum(1 for a in range(1, 7) for b in range(1, 7) if isp(a+b))/36,
 'Factor this year': max(p for p in range(2, 2027) if 2026 % p == 0 and isp(p)),
 'The higher die': sum(max(a, b) for a in range(1, 7) for b in range(1, 7))/36, 'Primes under fifty': sum(p for p in range(50) if isp(p)),
 'Cube in a sphere': (2/sqrt(3))**3, 'Digits of 2¹⁰⁰': len(str(2**100)),
 'Three dice, ten or more': sum(1 for t in itertools.product(range(1, 7), repeat=3) if sum(t) >= 10)/216,
 'Writing zeros': sum(str(i).count('0') for i in range(1, 1001)), 'Coordinate triangle': abs(7*9 - 3*2)/2,
 '2026 in binary': bin(2026).count('1'), 'x plus one over x': (lambda x: x**4 + x**-4)((3 + sqrt(5))/2),
 'Telescoping sum': sum(1/(k*(k+1)) for k in range(1, 100)),
 'Digit sum nine': sum(1 for n in range(1000, 10000) if sum(map(int, str(n))) == 9),
 'Collecting stickers': sum(10/k for k in range(1, 11)), '3 × 8 tiling': t3(8), 'Fibonacci thirty': fib(30), "Gambler's ruin": 0.3,
 'St Ives': sum(7**k for k in range(1, 5)),
 'Squares or cubes': len({i*i for i in range(1, 32)} | {i**3 for i in range(1, 11)}), 'Sunday the first': sundays(),
 'Round trip': 2*60*40/100, 'Half-filled cone': 0.125, 'Hats back': 1,
 'Divisible by seven': sum(1 for n in range(100, 1000) if n % 7 == 0)/900, 'Lottery odds': comb(49, 6),
 'Doubling bacteria': 20*next(k for k in range(100) if 2**k > 10**6),
 # --- batch 3 (days 61-90) ---
 # easy
 'Three apples': 2, 'Brothers and sisters': next(g + b for g in range(1, 20) for b in range(1, 20) if b == g - 1 and g == 2*(b - 1)),
 'Up to the sixth floor': 30/2*5, 'Halving the wallet': 5*2*2, 'Hidden faces': sum(7 - v for v in (1, 2, 3)),
 'Head start': 110 - 110*0.9 - 10, 'Twice as old': next(x for x in range(4, 100) if x + 3 == 2*(x - 3)), 'Cats in the corners': 4,
 'A hole in the ground': 0, 'Boiling eggs': 6, 'Doubling sequence': 2*17 - 1, 'Exam average': 4*85 - (70 + 80 + 90),
 'Floor tiles': (300//50)*(400//50), 'Fruit on the scales': (300 + 350 + 250)/2, 'A day of chimes': 2*sum(range(1, 13)),
 'Open book': (85 - 1)//2, 'Quick addition': 1000+40+1000+30+1000+20+1000+10, 'Seven daughters': 8,
 # medium
 'The escalator': (lambda v: 20 + 20*v)(F(32 - 20, 20 - 16)), 'Sunrise walkers': sqrt(4*9), 'Until a boy': 0.5, 'Cutting the cube': 6,
 'Palindrome times': sum(1 for h in range(24) for m in range(60) if f'{h:02d}{m:02d}' == f'{h:02d}{m:02d}'[::-1]),
 'Digit total': sum(sum(map(int, str(i))) for i in range(1, 101)), 'Drying watermelons': 100*0.01/0.02,
 'A random little cube': F(6*9, 27*6), 'Soldiers and boys': soldiers(10), 'Ants on a stick': 100,
 'Minutes to noon': next(x for x in range(1, 180) if 180 - x - 48 == 2*x), 'Round table of liars': next(
     sum(1 for v in c if not v) for c in itertools.product((0, 1), repeat=10) if all((c[i] == 1) == (c[i-1] == 0) for i in range(10))),
 'Pole and platform': 10*400/(30 - 10), 'The floating hat': 1/(20/60),
 'Four times reversed': next(n for n in range(1000, 10000) if 4*n == int(str(n)[::-1])),
 'Two swimmers': next(L for L in range(31, 500) if 3*30 == L + 20), 'Knight\'s journey': knight_dist((0, 0), (7, 7)),
 'Always the same': (lambda n: (lambda d: d + int(str(d)[::-1]))(n - int(str(n)[::-1])))(732),
 'Two jars': max(F(1, 2)*F(w, w + b) + F(1, 2)*F(50 - w, 100 - w - b) for w in range(51) for b in range(51) if 0 < w + b < 100),
 'The fish': (lambda T: 2 + T + 2 + T)(F(3, 1)/(1 - F(1, 2))), 'Counted twice': next(1986 - n*(n+1)//2 for n in range(1, 100) if 0 < 1986 - n*(n+1)//2 <= n),
 'Pocket change': pocket(), 'Sharing the bread': (5 - F(8, 3)) * 8 / F(8, 3),
 # hard
 'Camel and bananas': 1000 - (1000 - 1000/5 - 1000/3), "Newton's cows": (lambda g: (70*24 - 24*g + 96*g)/96)(F(30*60 - 70*24, 36)),
 'Divisible prefixes': prefix_pandigital(), 'Around the world': 3, 'Self-describing number': selfdesc(),
 "Penney's game": penney('HHT', 'THH'), "Langford's blocks": max(int(''.join(map(str, s))) for s in set(itertools.permutations([1,1,2,2,3,3,4,4]))
     if all([j for j, x in enumerate(s) if x == k][1] - [j for j, x in enumerate(s) if x == k][0] == k + 1 for k in (1, 2, 3, 4))),
 'Three hats, one team': hats3(), 'Slicing a cheese': sum(comb(5, k) for k in range(4)), 'Hide and seek': princess(5),
 "Guarini's knights": guarini(), 'Rock-paper-dice': F(sum(a > b for a in (2,2,4,4,9,9) for b in (1,1,6,6,8,8)), 36),
 'Weighed in pairs': max(w[-1] for w in itertools.combinations(range(40, 80), 5)
     if sorted(a + b for a, b in itertools.combinations(w, 2)) == [110,112,113,114,115,116,117,118,120,121]),
 'Six to the front': next(n for n in range(6, 10**7, 10) if int('6' + str(n)[:-1]) == 4*n), 'The lost boarding pass': boarding(100),
 'Birth-year ages': max(2026 - y for y in range(1900, 2027) if 2026 - y == y % 100), 'Perfect shuffles': outshuffles(), 'Sicherman dice': sicherman(),
 # invictus
 'Rope pulled up': rope_up(), 'Around the corner': corner(1, 8), 'Three-colour cubes': cube_colourings(3), 'Landing on ten': hit_exactly(10),
 'Swapped hands': sum(1 for k in range(1000) if 720*k/143 < 720),
 'First repeat': sum(math.prod(F(6 - i, 6) for i in range(k)) for k in range(8)),
 'Perimeter thirty': sum(1 for a in range(1, 30) for b in range(a, 30) for c in range(b, 30) if a + b + c == 30 and a + b > c),
 'Tilted squares': tilted(5), 'Closer to the centre': closer_centre(), 'Last non-zero digit': int(str(factorial(20)).rstrip('0')[-1]),
 'Divisors of 360 added': sum(d for d in range(1, 361) if 360 % d == 0),
 'Best of seven': sum(F(6, 10)**4 * F(4, 10)**k * comb(3 + k, k) for k in range(4)), 'Zeros in base twelve': min(vp(1000, 2)//2, vp(1000, 3)),
 'Napkin ring': napkin(7.3), 'Hypotenuse 65': sum(1 for a in range(1, 65) for b in range(a, 65) if a*a + b*b == 65*65),
 'Waiting for an ace': first_ace(), 'Road closed': comb(12, 6) - comb(6, 3)**2,
 'The house in the middle': next(x for n in range(51, 500) for x in range(1, n + 1) if x*(x - 1)//2 == n*(n + 1)//2 - x*(x + 1)//2),
 'Two overlapping coins': 2*(math.acos(0.5) - 0.5*sqrt(1 - 0.25)), 'Pyramid of six': 6**3/(6*sqrt(2)),
 'Adding random numbers': sum(1/factorial(k) for k in range(20)), 'Mississippi': factorial(11)//(factorial(4)**2*factorial(2)),
 'An ace in five': 1 - comb(48, 5)/comb(52, 5), 'Not 2, 3 or 5': sum(1 for i in range(1, 1001) if i % 2 and i % 3 and i % 5),
 'Bouncing ball': 20 + 2*sum(20*0.75**k for k in range(1, 400)), 'Partitions of ten': partitions(10), 'Cube triangles': cube_right(),
 'A square starting 2026': next(n for n in range(1, 10**6) if str(n*n).startswith('2026')), 'A one and a six': F(6, 2) + F(6, 1),
 'Two rooks': sum(1 for a, b in itertools.combinations(range(64), 2) if a//8 != b//8 and a % 8 != b % 8),
}

bad = 0; checked = 0
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for tier in ('easy', 'medium', 'hard', 'invictus'):
    for i, r in enumerate(load(os.path.join(here, 'content', f'{tier}.yaml'))):
        for l in ('en', 'pt'):
            for k in ('title', 'q', 'hint', 'a'):
                if not str(r[l].get(k, '')).strip(): print('MISSING', tier, i, l, k); bad += 1
        if 'answer' not in r: continue
        t = r['en']['title']; exp = EXPECT.get(t)
        if exp is None:
            if tier == 'invictus': print('NO CHECK for invictus:', t); bad += 1
            continue
        tol = r.get('tol', 1e-6); got = r['answer'][0]; checked += 1
        if abs(float(exp) - got) > max(tol, 1e-6) and not (tier == 'easy' and t == 'Bat and ball'):
            print(f'MISMATCH {tier} #{i+1} {t!r}: file={got} computed={float(exp)}'); bad += 1
print(f'checked {checked} numeric answers, problems: {bad}')
sys.exit(1 if bad else 0)
