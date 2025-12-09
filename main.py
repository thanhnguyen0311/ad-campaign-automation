import tkinter as tk

from src.views.layouts.SideBar import SideBar

class Login(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Loopify")
        self.geometry("500x500")


class HomePage(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Loopify")
        self.geometry("1400x600")
        SideBar(self)
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def display_message(self, message):
        print(message)

    def on_close(self):
        self.destroy()


if __name__ == '__main__':
    app = HomePage()
    app.mainloop()
