from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.button import Button       # <-- import Button
from kivy.properties import StringProperty  # <-- import StringProperty

class Root(ScreenManager):
    pass

class NavButton(Button):
    icon = StringProperty('')
    text_label = StringProperty('')  # avoid conflict with Button.text

class GreenDiscountApp(App):
    def build(self):
        return Builder.load_file("design.kv")

if __name__ == "__main__":
    GreenDiscountApp().run()
