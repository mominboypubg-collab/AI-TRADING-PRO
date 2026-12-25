import json
import threading

import certifi
import requests
from kivy.app import App
from kivy.clock import Clock
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout

COINS = ["BTC", "ETH", "SOL", "XRP", "BNB"]
URL = "https://data-api.binance.vision/api/v3/ticker/24hr"

KV = """
<Cell@Label>:
    font_size: "16sp"

<Root>:
    orientation: "vertical"
    padding: dp(16)
    spacing: dp(10)
    canvas.before:
        Color:
            rgba: 0.04, 0.05, 0.07, 1
        Rectangle:
            pos: self.pos
            size: self.size
    Label:
        text: "AI TRADING PRO  |  DEMO"
        font_size: "20sp"
        bold: True
        size_hint_y: None
        height: dp(56)
    GridLayout:
        id: table
        cols: 3
        row_default_height: dp(46)
        row_force_default: True
    Label:
        id: status
        text: "Yuklanmoqda..."
        size_hint_y: None
        height: dp(30)
    Button:
        text: "Yangilash"
        size_hint_y: None
        height: dp(52)
        background_normal: ""
        background_color: 0.12, 0.55, 0.4, 1
        on_release: root.refresh()
"""


class Root(BoxLayout):
    busy = False

    def build_table(self):
        from kivy.factory import Factory
        self.rows = {}
        for coin in COINS:
            name = Factory.Cell(text=coin + " / USDT")
            price = Factory.Cell(text="-")
            change = Factory.Cell(text="-")
            for widget in (name, price, change):
                self.ids.table.add_widget(widget)
            self.rows[coin + "USDT"] = (price, change)

    def refresh(self, *args):
        if self.busy:
            return
        self.busy = True
        threading.Thread(target=self.fetch, daemon=True).start()

    def fetch(self):
        try:
            symbols = json.dumps([c + "USDT" for c in COINS], separators=(",", ":"))
            r = requests.get(URL, params={"symbols": symbols},
                             timeout=10, verify=certifi.where())
            r.raise_for_status()
            data = r.json()
            Clock.schedule_once(lambda dt: self.show(data))
        except Exception:
            Clock.schedule_once(lambda dt: self.fail())

    def show(self, data):
        for item in data:
            price, change = self.rows[item["symbol"]]
            value = float(item["lastPrice"])
            percent = float(item["priceChangePercent"])
            price.text = f"{value:,.4f}" if value < 10 else f"{value:,.2f}"
            change.text = f"{percent:+.2f}%"
            change.color = (0.2, 0.85, 0.55, 1) if percent >= 0 else (0.95, 0.35, 0.4, 1)
        self.ids.status.text = "Binance: yangilandi"
        self.busy = False

    def fail(self):
        self.ids.status.text = "Internet yoki Binance bilan aloqa yo'q"
        self.busy = False


class AITradingProApp(App):
    def build(self):
        Builder.load_string(KV)
        root = Root()
        root.build_table()
        root.refresh()
        Clock.schedule_interval(root.refresh, 15)
        return root


if __name__ == "__main__":
    AITradingProApp().run()
