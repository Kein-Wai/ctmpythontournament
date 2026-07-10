from tkinter import (
    LEFT,
    RIGHT,
    TOP,
    TRUE,
    Button,
    Frame,
    Label,
    W,
    Y,
)

from LigaMenu import LigaMenu
from MainFrame import MainFrame
from Partidos import Partidos
from TorneoMenu import TorneoMenu

global count
count = 0
global count2
count2 = 0


def only_numbers(char):
    return char.replace(".", "0", 1).isdigit()


class CompeticionMenu(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        self.row1 = Frame(self.master)
        self.row2 = Frame(self.master)
        self.row3 = Frame(self.master)
        self.row4 = Frame(self.master)

        self.boton_atras = Button(
            self.row_buttons, text="Atras", command=self.movePreviousPage
        )
        self.boton_torneos = Button(
            self.row1,
            text="Torneos",
            command=lambda: TorneoMenu(self.master, CompeticionMenu),
        )
        self.etiq_jugadores = Label(self.row1, text="Ver Torneos")
        self.boton_ligas = Button(
            self.row2,
            text="Ligas",
            command=lambda: LigaMenu(self.master, CompeticionMenu),
            state="disabled",
        )
        self.etiq_ligas = Label(self.row2, text="Ver Ligas")
        self.boton_partidos = Button(
            self.row3,
            text="Partidos",
            command=lambda: Partidos(self.master, CompeticionMenu),
        )
        self.etiq_partidos = Label(self.row3, text="Ver partidos")

        self.row1.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row2.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row3.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row4.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.boton_torneos.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_jugadores.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        self.boton_ligas.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_ligas.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        self.boton_partidos.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_partidos.pack(side=LEFT, expand=TRUE, padx=20, pady=5)

        self.boton_atras.pack(side=RIGHT, fill=Y, padx=10, pady=10)
