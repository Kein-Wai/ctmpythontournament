import sys
from tkinter import BOTH, BOTTOM, RIGHT, TOP, Button, Frame, Label, S, Y

from PIL import Image, ImageTk


class MainFrame(Frame):
    def __init__(self, container, previous_page=None):
        super().__init__(container)
        if previous_page:
            self.master.breadcrumbs.append(previous_page)

    def destroyFrame(self):
        for i in self.master.winfo_children():
            i.destroy()

    def defineBasics(self):
        self.row_buttons = Frame(self.master)
        self.boton_salir = Button(self.row_buttons, text="Salir", command=sys.exit)
        self.logo_original = Image.open(self.master.path_to_img).resize((60, 60))
        self.logo_tk = ImageTk.PhotoImage(self.logo_original)
        self.logo_ctm = Label(
            self.master,
            image=self.logo_tk,
            anchor="center",
        )
        self.logo_ctm.pack(side=TOP, padx=10, pady=5)

        self.row_buttons.pack(side=BOTTOM, anchor=S, fill=Y, padx=10, pady=10)
        self.boton_salir.pack(side=RIGHT, fill=Y, padx=10, pady=10)

    def movePreviousPage(self, anyid=None, poplast=False):
        # print(self.master.breadcrumbs)
        last_page = self.master.breadcrumbs[-1]
        self.master.breadcrumbs.pop()
        if poplast:
            self.master.breadcrumbs.pop()
        if anyid:
            last_page(self.master, anyid)
        else:
            last_page(self.master)

    def errMensajes(self, mensaje, tiempo=3000):
        self.mensajeador = Label(
            self.master,
            text=mensaje,
            foreground="yellow",
            background="black",
            borderwidth=5,
            anchor="e",
        )
        self.mensajeador.pack(side=BOTTOM, fill=BOTH, expand=True, padx=20, pady=5)
        self.master.after(tiempo, self.mensajeador.destroy)
