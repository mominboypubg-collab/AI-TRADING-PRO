from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.screenmanager import ScreenManager, Screen

KV = r"""
#:import dp kivy.metrics.dp

<MainScreen>:
    BoxLayout:
        orientation: "vertical"
        canvas.before:
            Color:
                rgba: (0.035, 0.047, 0.067, 1)
            Rectangle:
                pos: self.pos
                size: self.size

        BoxLayout:
            size_hint_y: None
            height: dp(58)
            padding: dp(16), 0
            Label:
                text: "[b]AI TRADING PRO[/b]"
                markup: True
                color: (0.95, 0.97, 1, 1)
                font_size: "19sp"
                halign: "left"
                text_size: self.size
                valign: "middle"
            Label:
                text: "DEMO"
                color: (0.15, 0.85, 0.55, 1)
                font_size: "12sp"
                size_hint_x: None
                width: dp(55)

        ScrollView:
            do_scroll_x: False
            BoxLayout:
                orientation: "vertical"
                padding: dp(16), dp(8)
                spacing: dp(12)
                size_hint_y: None
                height: self.minimum_height

                Label:
                    text: root.tr("Umumiy balans", "Total balance")
                    color: (0.62, 0.68, 0.76, 1)
                    font_size: "13sp"
                    size_hint_y: None
                    height: dp(22)
                    halign: "left"
                    text_size: self.size

                Label:
                    text: "10.00 USDT"
                    color: (1, 1, 1, 1)
                    font_size: "30sp"
                    bold: True
                    size_hint_y: None
                    height: dp(44)
                    halign: "left"
                    text_size: self.size

                GridLayout:
                    cols: 2
                    spacing: dp(10)
                    size_hint_y: None
                    height: dp(82)
                    BoxLayout:
                        orientation: "vertical"
                        padding: dp(12)
                        canvas.before:
                            Color:
                                rgba: (0.075, 0.095, 0.13, 1)
                            RoundedRectangle:
                                pos: self.pos
                                size: self.size
                                radius: [dp(12)]
                        Label:
                            text: root.tr("Bugungi foyda", "Today's P/L")
                            color: (0.62, 0.68, 0.76, 1)
                            font_size: "12sp"
                            halign: "left"
                            text_size: self.size
                        Label:
                            text: "+0.00 USDT"
                            color: (0.15, 0.85, 0.55, 1)
                            font_size: "17sp"
                            bold: True
                            halign: "left"
                            text_size: self.size
                    BoxLayout:
                        orientation: "vertical"
                        padding: dp(12)
                        canvas.before:
                            Color:
                                rgba: (0.075, 0.095, 0.13, 1)
                            RoundedRectangle:
                                pos: self.pos
                                size: self.size
                                radius: [dp(12)]
                        Label:
                            text: root.tr("Ochiq pozitsiya", "Open positions")
                            color: (0.62, 0.68, 0.76, 1)
                            font_size: "12sp"
                            halign: "left"
                            text_size: self.size
                        Label:
                            text: "0"
                            color: (1, 1, 1, 1)
                            font_size: "17sp"
                            bold: True
                            halign: "left"
                            text_size: self.size

                Label:
                    text: root.tr("Bozor", "Markets")
                    color: (1, 1, 1, 1)
                    font_size: "18sp"
                    bold: True
                    size_hint_y: None
                    height: dp(30)
                    halign: "left"
                    text_size: self.size

                GridLayout:
                    cols: 3
                    size_hint_y: None
                    height: dp(28)
                    Label:
                        text: root.tr("Aktiv", "Asset")
                        color: (0.55, 0.62, 0.7, 1)
                        halign: "left"
                        text_size: self.size
                    Label:
                        text: root.tr("Narx", "Price")
                        color: (0.55, 0.62, 0.7, 1)
                    Label:
                        text: root.tr("24 soat", "24h")
                        color: (0.55, 0.62, 0.7, 1)

                GridLayout:
                    cols: 3
                    size_hint_y: None
                    height: dp(4 * 48)
                    row_default_height: dp(48)
                    row_force_default: True
                    Label:
                        text: "BTC / USDT"
                        color: (1,1,1,1)
                        halign: "left"
                        text_size: self.size
                    Label:
                        text: "—"
                        color: (1,1,1,1)
                    Label:
                        text: "—"
                        color: (0.15,0.85,0.55,1)
                    Label:
                        text: "ETH / USDT"
                        color: (1,1,1,1)
                        halign: "left"
                        text_size: self.size
                    Label:
                        text: "—"
                        color: (1,1,1,1)
                    Label:
                        text: "—"
                        color: (0.15,0.85,0.55,1)
                    Label:
                        text: "SOL / USDT"
                        color: (1,1,1,1)
                        halign: "left"
                        text_size: self.size
                    Label:
                        text: "—"
                        color: (1,1,1,1)
                    Label:
                        text: "—"
                        color: (0.15,0.85,0.55,1)
                    Label:
                        text: "XRP / USDT"
                        color: (1,1,1,1)
                        halign: "left"
                        text_size: self.size
                    Label:
                        text: "—"
                        color: (1,1,1,1)
                    Label:
                        text: "—"
                        color: (0.15,0.85,0.55,1)

                BoxLayout:
                    orientation: "vertical"
                    size_hint_y: None
                    height: dp(112)
                    padding: dp(14)
                    spacing: dp(8)
                    canvas.before:
                        Color:
                            rgba: (0.075, 0.095, 0.13, 1)
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [dp(12)]
                    Label:
                        text: root.tr("AI BOT HOLATI", "AI BOT STATUS")
                        color: (0.62, 0.68, 0.76, 1)
                        font_size: "12sp"
                        halign: "left"
                        text_size: self.size
                    Label:
                        text: root.tr("Virtual rejim — savdo o‘chirilgan", "Paper mode — trading disabled")
                        color: (0.15, 0.85, 0.55, 1)
                        font_size: "15sp"
                        bold: True
                        halign: "left"
                        text_size: self.size
                    Label:
                        text: root.tr("100 strategiya va agentlar keyingi bosqichda ulanadi.", "100 strategies and agents will be connected in the next stage.")
                        color: (0.72, 0.77, 0.84, 1)
                        font_size: "11sp"
                        halign: "left"
                        text_size: self.size

        BoxLayout:
            size_hint_y: None
            height: dp(62)
            padding: dp(5), dp(5)
            spacing: dp(2)
            canvas.before:
                Color:
                    rgba: (0.055, 0.07, 0.095, 1)
                Rectangle:
                    pos: self.pos
                    size: self.size
            Button:
                text: root.tr("Bosh sahifa", "Home")
                background_normal: ""
                background_color: (0.12, 0.48, 0.35, 0.35)
                color: (0.25, 0.9, 0.62, 1)
                font_size: "11sp"
            Button:
                text: root.tr("Bozor", "Markets")
                background_normal: ""
                background_color: (0,0,0,0)
                color: (0.68,0.73,0.8,1)
                font_size: "11sp"
            Button:
                text: root.tr("Savdo", "Trade")
                background_normal: ""
                background_color: (0,0,0,0)
                color: (0.68,0.73,0.8,1)
                font_size: "11sp"
            Button:
                text: "AI Bot"
                background_normal: ""
                background_color: (0,0,0,0)
                color: (0.68,0.73,0.8,1)
                font_size: "11sp"
            Button:
                text: root.tr("Hamyon", "Wallet")
                background_normal: ""
                background_color: (0,0,0,0)
                color: (0.68,0.73,0.8,1)
                font_size: "11sp"

"""

class MainScreen(Screen):
    language = StringProperty("uz")

    def tr(self, uz, en):
        return uz if self.language == "uz" else en

class AITradingProApp(App):
    def build(self):
        Builder.load_string(KV)
        sm = ScreenManager()
        screen = MainScreen(name="home")
        sm.add_widget(screen)
        return sm

if __name__ == "__main__":
    AITradingProApp().run()
