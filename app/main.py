import json
import threading
import time

import certifi
import requests
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.storage.jsonstore import JsonStore
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.screenmanager import NoTransition, Screen, ScreenManager
from kivy.uix.spinner import Spinner

import brain

COINS = ["BTC", "ETH", "SOL", "XRP", "BNB"]
API = "https://data-api.binance.vision/api/v3/"
GREEN = (0.05, 0.8, 0.5, 1)
RED = (0.96, 0.27, 0.36, 1)
YELLOW = (0.99, 0.82, 0.2, 1)
WHITE = (0.92, 0.93, 0.95, 1)
CARD = (0.13, 0.15, 0.19, 1)
START = 10000.0
FEE = 0.001


def get(path, params):
    r = requests.get(API + path, params=params, timeout=8, verify=certifi.where())
    r.raise_for_status()
    return r.json()


def label(text="", size=16, color=WHITE, h=42):
    return Label(text=text, font_size=str(size) + "sp", color=color,
                 halign="center", size_hint_y=None, height=dp(h))


def button(text, color, action, h=52):
    b = Button(text=text, background_normal="", background_color=color,
               size_hint_y=None, height=dp(h))
    b.bind(on_release=lambda x: action())
    return b


class AITradingProApp(App):
    def build(self):
        Window.clearcolor = (0.07, 0.08, 0.11, 1)
        self.prices, self.cool = {}, {}
        self.updated = 0
        self.busy = self.auto = False
        self.store = JsonStore(self.user_data_dir + "/demo.json")
        if self.store.exists("acc"):
            self.acc = self.store.get("acc")
        else:
            self.acc = {"usdt": START, "coins": {}}
        self.acc.setdefault("stops", {})

        self.sm = ScreenManager(transition=NoTransition())
        home = self.page("home", "AI TRADING PRO  |  DEMO")
        self.total = label("...", 32, WHITE, 70)
        self.pnl = label("", 18)
        self.status = label("Yuklanmoqda...", 14)
        for w in (label("Umumiy demo balans", 14), self.total, self.pnl, self.status):
            home.add_widget(w)

        market = self.page("market", "Bozor")
        grid = GridLayout(cols=3, size_hint_y=None, height=dp(250),
                          row_default_height=dp(50), row_force_default=True)
        self.rows = {}
        for c in COINS:
            price, change = label("-"), label("-")
            for w in (label(c + " / USDT"), price, change):
                grid.add_widget(w)
            self.rows[c] = (price, change)
        market.add_widget(grid)

        trade = self.page("trade", "Demo savdo")
        self.coin = Spinner(text="BTC", values=COINS, size_hint_y=None,
                            height=dp(50), background_color=CARD)
        self.coin.bind(text=lambda *a: self.render())
        self.price = label("-", 30, GREEN, 70)
        self.cash = label("")
        self.message = label("", 14)
        for w in (self.coin, self.price, self.cash,
                  button("100 USDT ga SOTIB OLISH", GREEN, self.buy),
                  button("Hammasini SOTISH", RED, self.sell),
                  self.message):
            trade.add_widget(w)

        robot = self.page("robot", "AI Robot: 8 agent, 15 strategiya")
        self.toggle_btn = button("Avto savdo: O'CHIQ", CARD, self.toggle)
        robot.add_widget(self.toggle_btn)
        robot.add_widget(button("BACKTEST (tanlangan tanga)", CARD, self.test))
        self.signals = {}
        for c in COINS:
            self.signals[c] = label(c + ": hisoblanmoqda...", 14, WHITE, 62)
            robot.add_widget(self.signals[c])
        self.log = label("Robot faqat ilova ochiqligida ishlaydi", 13)
        robot.add_widget(self.log)

        wallet = self.page("wallet", "Hamyon")
        self.wallet = label("", 17, WHITE, 300)
        wallet.add_widget(self.wallet)

        root = BoxLayout(orientation="vertical")
        root.add_widget(self.sm)
        menu = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(1))
        for name, title in (("home", "Bosh"), ("market", "Bozor"),
                            ("trade", "Savdo"), ("robot", "Robot"),
                            ("wallet", "Hamyon")):
            menu.add_widget(button(title, CARD, lambda n=name: self.open(n), 60))
        root.add_widget(menu)

        self.render()
        self.refresh()
        self.analyse()
        Clock.schedule_interval(self.refresh, 1)
        Clock.schedule_interval(self.analyse, 30)
        return root

    def page(self, name, title):
        screen = Screen(name=name)
        box = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(8))
        box.add_widget(label(title, 20, YELLOW, 50))
        screen.add_widget(box)
        self.sm.add_widget(screen)
        Clock.schedule_once(lambda dt: box.add_widget(BoxLayout()))
        return box

    def open(self, name):
        self.sm.current = name

    def toggle(self):
        self.auto = not self.auto
        self.toggle_btn.text = "Avto savdo: " + ("YOQILGAN" if self.auto else "O'CHIQ")
        self.toggle_btn.background_color = GREEN if self.auto else CARD

    def refresh(self, *args):
        if not self.busy:
            self.busy = True
            threading.Thread(target=self.load_prices, daemon=True).start()

    def load_prices(self):
        try:
            symbols = json.dumps([c + "USDT" for c in COINS], separators=(",", ":"))
            data = get("ticker/24hr", {"symbols": symbols})
            Clock.schedule_once(lambda dt: self.show(data))
        except Exception:
            Clock.schedule_once(lambda dt: self.fail())

    def show(self, data):
        for item in data:
            coin = item["symbol"][:-4]
            price = float(item["lastPrice"])
            percent = float(item["priceChangePercent"])
            self.prices[coin] = price
            p, ch = self.rows[coin]
            p.text = f"{price:,.4f}" if price < 10 else f"{price:,.2f}"
            ch.text = f"{percent:+.2f}%"
            ch.color = GREEN if percent >= 0 else RED
        self.updated = time.time()
        self.status.text = "Yangilandi: " + time.strftime("%H:%M:%S")
        self.busy = False
        self.monitor()
        self.render()

    def fail(self):
        self.status.text = "Binance bilan aloqa yo'q"
        self.busy = False

    def monitor(self):
        for coin, (stop, target) in list(self.acc["stops"].items()):
            price = self.prices.get(coin)
            if price and (price <= stop or price >= target):
                self.cool[coin] = time.time() + 900
                self.close(coin, price)
                self.log.text = f"Robot yopdi: {coin} ({price})"

    def analyse(self, *args):
        threading.Thread(target=self.load_signals, daemon=True).start()

    def load_signals(self):
        for c in COINS:
            try:
                data = get("klines", {"symbol": c + "USDT",
                                      "interval": "15m", "limit": 100})
                result = brain.decide(data[:-1])
            except Exception:
                result = ("KUTISH", "aloqa yo'q")
            Clock.schedule_once(lambda dt, c=c, r=result: self.show_signal(c, r))

    def show_signal(self, coin, result):
        signal, text = result
        item = self.signals[coin]
        item.text = f"{coin}: {text}"
        item.color = {"LONG": GREEN, "SHORT": RED}.get(signal, YELLOW)
        if self.auto and signal == "LONG":
            self.execute(coin, text)

    def execute(self, coin, text):
        price = self.prices.get(coin)
        if (not price or "SL" not in text or time.time() - self.updated > 10
                or coin in self.acc["coins"] or self.acc["usdt"] < 100
                or time.time() < self.cool.get(coin, 0)):
            return
        words = text.split()
        stop = float(words[words.index("SL") + 1])
        target = float(words[words.index("TP") + 1])
        if not stop < price < target:
            return
        self.open_trade(coin, price)
        self.acc["stops"][coin] = [stop, target]
        self.save()
        self.log.text = f"Robot sotib oldi: {coin} ({price})"

    def open_trade(self, coin, price):
        coins = self.acc["coins"]
        coins[coin] = coins.get(coin, 0) + 100 * (1 - FEE) / price
        self.acc["usdt"] -= 100

    def close(self, coin, price):
        amount = self.acc["coins"].pop(coin, 0)
        self.acc["stops"].pop(coin, None)
        self.acc["usdt"] += amount * price * (1 - FEE)
        self.save()

    def fresh_price(self):
        if time.time() - self.updated > 10:
            self.message.text = "Narx eskirgan, internetni tekshiring"
            return None
        return self.prices.get(self.coin.text)

    def buy(self):
        price = self.fresh_price()
        if not price:
            return
        if self.acc["usdt"] < 100:
            self.message.text = "Demo USDT yetarli emas"
            return
        self.open_trade(self.coin.text, price)
        self.acc["stops"].pop(self.coin.text, None)
        self.message.text = "Sotib olindi: " + self.coin.text
        self.save()

    def sell(self):
        price = self.fresh_price()
        if not price:
            return
        if self.coin.text not in self.acc["coins"]:
            self.message.text = "Sotadigan " + self.coin.text + " yo'q"
            return
        self.message.text = "Sotildi: " + self.coin.text
        self.close(self.coin.text, price)

    def save(self):
        self.store.put("acc", **self.acc)
        self.render()

    def render(self):
        coins = self.acc["coins"]
        price = self.prices.get(self.coin.text)
        self.price.text = f"{price:,.4f} USDT" if price else "-"
        self.cash.text = f"Bo'sh: {self.acc['usdt']:,.2f} USDT"
        lines = [f"USDT: {self.acc['usdt']:,.2f}"]
        lines += [f"{c}: {a:.6f}" for c, a in coins.items()]
        self.wallet.text = "\n\n".join(lines)
        if all(c in self.prices for c in coins):
            total = self.acc["usdt"] + sum(a * self.prices[c] for c, a in coins.items())
            diff = total - START
            self.total.text = f"{total:,.2f} USDT"
            self.pnl.text = f"Foyda/zarar: {diff:+,.2f} USDT"
            self.pnl.color = GREEN if diff >= 0 else RED

    def test(self):
        coin = self.coin.text
        self.log.text = coin + ": hisoblanmoqda..."

        def run():
            try:
                data = get("klines", {"symbol": coin + "USDT",
                                      "interval": "15m", "limit": 1000})
                n, w, t = brain.backtest(data[:-1])
                msg = f"{coin}: {n} savdo, {w} yutuq, natija {t:+.2f}$"
            except Exception:
                msg = "Backtest bajarilmadi"
            Clock.schedule_once(lambda dt: setattr(self.log, "text", msg))

        threading.Thread(target=run, daemon=True).start()


if __name__ == "__main__":
    AITradingProApp().run() 
