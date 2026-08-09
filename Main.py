# some schedule stuff
# ishan
# 9 aug

import tkinter
import customtkinter as ctk 


ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"



class App(ctk.CTk):

   def  __init__(self):
        super().__init__()

        # Configure window

        self.title("SAC Schedule maker ")
        self.geometry(f"{1100}x{580}")
    





if __name__ == "__main__":
    app = App()
    app.mainloop()
