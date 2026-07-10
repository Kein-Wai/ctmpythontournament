from tkinter import LEFT, TOP, TRUE, Button, Frame, Label, W, Y

from ClubMenu import ClubMenu
from CompeticionMenu import CompeticionMenu
from MainFrame import MainFrame
from PlayerMenu import PlayerMenu
from Ranking import Ranking


class MainMenu(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        self.row1 = Frame(self.master)
        self.row2 = Frame(self.master)
        self.row3 = Frame(self.master)
        self.row4 = Frame(self.master)

        self.boton_jugadores = Button(
            self.row1,
            text="Jugadores",
            command=lambda: PlayerMenu(self.master, MainMenu),
        )
        self.etiq_jugadores = Label(
            self.row1, text="Ver, añadir, editar o borrar jugadores"
        )
        self.boton_clubes = Button(
            self.row2, text="Clubes", command=lambda: ClubMenu(self.master, MainMenu)
        )
        self.etiq_clubes = Label(self.row2, text="Ver, añadir, editar o borrar clubes")
        self.boton_torneos = Button(
            self.row3,
            text="Competiciones",
            command=lambda: CompeticionMenu(self.master, MainMenu),
        )
        self.etiq_torneos = Label(self.row3, text="Ver, añadir o editar competiciones")
        self.boton_ranking = Button(
            self.row4, text="Ranking", command=lambda: Ranking(self.master, MainMenu)
        )
        self.etiq_ranking = Label(self.row4, text="Ver el ranking de jugadores")

        self.row1.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row2.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row3.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row4.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.boton_jugadores.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_jugadores.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        self.boton_clubes.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_clubes.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        self.boton_torneos.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_torneos.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        self.boton_ranking.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_ranking.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
