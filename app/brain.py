def ema_list(values, n):
    k = 2 / (n + 1)
    out = [values[0]]
    for v in values[1:]:
        out.append(out[-1] + (v - out[-1]) * k)
    return out


def sma(values, n):
    return sum(values[-n:]) / n


def rsi(c, n=14):
    d = [b - a for a, b in zip(c[-n - 1:], c[-n:])]
    up = sum(x for x in d if x > 0)
    down = -sum(x for x in d if x < 0)
    return 50 if up + down == 0 else 100 * up / (up + down)


def side(buy, sell):
    return 1 if buy else -1 if sell else 0


def strategies(o, h, l, c, v):
    p = c[-1]
    macd = [a - b for a, b in zip(ema_list(c, 12), ema_list(c, 26))]
    mid = sma(c, 20)
    dev = (sum((x - mid) ** 2 for x in c[-20:]) / 20) ** 0.5
    low, high = min(l[-14:]), max(h[-14:])
    stoch = 100 * (p - low) / (high - low) if high > low else 50
    tp = [(a + b + x) / 3 for a, b, x in zip(h, l, c)]
    mean = sma(tp, 20)
    md = sum(abs(x - mean) for x in tp[-20:]) / 20
    cci = (tp[-1] - mean) / (0.015 * md) if md else 0
    vol = sum(v[-20:])
    vwap = sum(a * b for a, b in zip(tp[-20:], v[-20:])) / vol if vol else p
    loud = v[-1] > 1.5 * sma(v, 20)
    r = rsi(c)
    e9, e21 = ema_list(c, 9)[-1], ema_list(c, 21)[-1]
    e20, e50 = ema_list(c, 20)[-1], ema_list(c, 50)[-1]
    return [
        side(e9 > e21, e9 < e21),
        side(e20 > e50, e20 < e50),
        side(sma(c, 10) > sma(c, 30), sma(c, 10) < sma(c, 30)),
        side(p > sma(c, 50), p < sma(c, 50)),
        side(macd[-1] > ema_list(macd, 9)[-1], macd[-1] < ema_list(macd, 9)[-1]),
        side(r > 55, r < 45),
        side(r < 30, r > 70),
        side(p < mid - 2 * dev, p > mid + 2 * dev),
        side(stoch < 20, stoch > 80),
        side(p > max(h[-21:-1]), p < min(l[-21:-1])),
        side(p > c[-11], p < c[-11]),
        side(cci > 100, cci < -100),
        side(loud and p > o[-1], loud and p < o[-1]),
        side(p > vwap, p < vwap),
        side(c[-1] > c[-2] > c[-3], c[-1] < c[-2] < c[-3]),
    ]


def decide(candles, balance=10000):
    # Scanner agent: ma'lumotni ajratadi
    o, h, l, c, v = ([float(k[i]) for k in candles] for i in range(1, 6))
    # Analyst + Strategy agent: 15 ta ovoz
    votes = strategies(o, h, l, c, v)
    buy, sell = votes.count(1), votes.count(-1)
    # Signal agent
    signal = "LONG" if buy - sell >= 5 else "SHORT" if sell - buy >= 5 else "KUTISH"
    # Guard agent: bozor juda keskin bo'lsa kutadi
    atr = sum(max(h[i] - l[i], abs(h[i] - c[i - 1]), abs(l[i] - c[i - 1]))
              for i in range(-14, 0)) / 14
    price = c[-1]
    if atr / price > 0.03:
        signal = "KUTISH"
    text = f"{signal}  (ha {buy} / yo'q {sell})"
    # Risk + Position agent: 1% xavf
    if signal != "KUTISH" and atr > 0:
        s = 1 if signal == "LONG" else -1
        stop, target = price - s * 1.5 * atr, price + s * 3 * atr
        size = min(balance, balance * 0.01 / (1.5 * atr / price))
        text += f"\nSL {stop:.4f}  TP {target:.4f}  hajm {size:.0f}$"
    return signal, text
def backtest(candles):
    trades, wins, total, pos = 0, 0, 0.0, None
    for i in range(100, len(candles)):
        o, h, l = (float(candles[i][n]) for n in (1, 2, 3))
        if pos is None:
            signal, text = decide(candles[i - 100:i])
            if signal != "LONG":
                continue
            words = text.split()
            stop = float(words[words.index("SL") + 1])
            target = float(words[words.index("TP") + 1])
            if not stop < o < target:
                continue
            pos = (o, stop, target)
        entry, stop, target = pos
        if l <= stop or h >= target:
            price = min(o, stop) if l <= stop else target
            result = 100 * (0.999 * 0.999 * price / entry - 1)
            total += result
            trades += 1
            wins += result > 0
            pos = None
    return trades, wins, total
