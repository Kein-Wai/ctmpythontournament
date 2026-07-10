import os
import pathlib
import sys
import time
from os import path
from sqlite3 import Error as sqlerr
from tkinter import (
    BOTH,
    BOTTOM,
    CENTER,
    LEFT,
    NO,
    RIGHT,
    TOP,
    Button,
    Entry,
    Frame,
    Label,
    Radiobutton,
    Scrollbar,
    StringVar,
    W,
    X,
    Y,
    filedialog,
    messagebox,
    ttk,
)

from openpyxl import load_workbook
from tkcalendar import DateEntry

import Constants
import TorneoMenu
from MainFrame import MainFrame
from Torneo import Torneo

global count
count = 0
global count2
count2 = 0


def only_numbers(char):
    return char.replace(".", "0", 1).isdigit()


def only_min_max_numbers(char, min, max):

    return char.replace(".", "0", 1).isdigit() and (min <= int(char) <= max)


class TorneoAdd(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        self.nombre_torneo = StringVar(value="")
        self.num_jug = StringVar(value="6")
        self.num_grup = StringVar(value="2")
        self.num_grup_jugadores = StringVar(value="3")
        self.tipo_torneo = StringVar(value="Interno")
        self.nivel_torneo = StringVar(value="Intermedio")
        self.mensajes = StringVar(value="")
        self.sembrado = StringVar(value="s")
        self.directory = StringVar(value="")
        self.jug_totals = StringVar(value="")
        self.jug_eleg = StringVar(value="Jugadores elegidos: 0")
        self.tipo_eliminatoria = StringVar(value="Llave A")
        self.jug_eliminatoria = StringVar(value="2")
        self.total_clasifican = StringVar(value="Total Clasifican: 4")
        self.sorteo_eliminatoria = StringVar(value="Orden")
        self.todos_clasifican = StringVar(value="No")

        self.directory.set(pathlib.Path().resolve())
        self.fecha_torneo = None

        self.lplayers = []

        self.validation = self.register(only_numbers)
        self.minmaxval = self.register(only_min_max_numbers)
        now = time.localtime()

        self.rowdescription = Frame(self.master)
        self.row1 = Frame(self.master)
        self.row2 = Frame(self.master)
        self.row3 = Frame(self.master)
        self.rowgrupos = Frame(self.master)
        self.row4 = Frame(self.master)
        self.rowrondas = Frame(self.master)
        self.row5 = Frame(self.master)
        self.row6 = Frame(self.master)
        self.row7 = Frame(self.master)

        self.cell1 = Frame(self.row1)
        self.cell2 = Frame(self.row2)
        self.cell3 = Frame(self.row3)
        self.cell4 = Frame(self.row3)
        self.cell5 = Frame(self.row4)
        self.cell6 = Frame(self.row4)

        self.cell7 = Frame(self.row5)
        self.cell8 = Frame(self.row5)
        self.cell9 = Frame(self.row6)
        self.cell10 = Frame(self.row6)

        self.etiq_desc = Label(
            self.rowdescription, text="General:", font=("calligraphic", 12)
        )

        self.etiq_fecha_torneo = Label(
            self.cell1, text="Fecha Torneo:", font=("calligraphic", 12)
        )
        self.calendario_torneo = DateEntry(
            self.cell1,
            selectmode="day",
            year=now.tm_year,
            month=now.tm_mon,
            day=now.tm_mday,
        )

        self.etiq_nombre_torneo = Label(
            self.cell1, text="Nombre Torneo:", font=("calligraphic", 12)
        )
        self.entry_nombre_torneo = Entry(
            self.cell1,
            textvariable=self.nombre_torneo,
            validate="key",
        )

        self.etiq_num_jug = Label(
            self.cell2, text="Numero Total Jugadores:", font=("calligraphic", 12)
        )
        self.entry_num_jug = Entry(
            self.cell2,
            textvariable=self.num_jug,
            validate="key",
        )

        self.etiq_tipo_torneo = Label(
            self.cell3, text="Tipo Torneo:", font=("calligraphic", 12)
        )
        self.radio_tipo_1 = Radiobutton(
            self.cell3,
            text="Interno",
            variable=self.tipo_torneo,
            value="Interno",
            command=None,
        )
        self.radio_tipo_2 = Radiobutton(
            self.cell3,
            text="Abierto",
            variable=self.tipo_torneo,
            value="Abierto",
            command=None,
        )
        self.radio_tipo_3 = Radiobutton(
            self.cell3,
            text="Oficial",
            variable=self.tipo_torneo,
            value="Oficial",
            command=None,
        )

        self.etiq_nivel_torneo = Label(
            self.cell4, text="Nivel del Torneo:", font=("calligraphic", 12)
        )
        self.radio_nivel_1 = Radiobutton(
            self.cell4,
            text="Principiante",
            variable=self.nivel_torneo,
            value="Principiante",
            command=None,
        )
        self.radio_nivel_2 = Radiobutton(
            self.cell4,
            text="Intermedio",
            variable=self.nivel_torneo,
            value="Intermedio",
            command=None,
        )
        self.radio_nivel_3 = Radiobutton(
            self.cell4,
            text="Avanzado",
            variable=self.nivel_torneo,
            value="Avanzado",
            command=None,
        )
        self.radio_nivel_4 = Radiobutton(
            self.cell4,
            text="Mixto",
            variable=self.nivel_torneo,
            value="Mixto",
            command=None,
        )

        # self.etiq_num_grupos = Label(self.cell5 , text="Numero Total Grupos:")
        # self.spin_num_grupos = Entry(self.cell5 ,textvariable=self.num_grup,  validate="key", validatecommand=(self.validation, '%S'))
        self.etiq_grp = Label(self.rowgrupos, text="Grupos:", font=("calligraphic", 12))

        self.etiq_num_grupos = Label(
            self.cell5, text="Numero Total Grupos:", font=("calligraphic", 12)
        )
        self.spin_num_grupos = Entry(
            self.cell5,
            textvariable=self.num_grup,
            validate="key",
        )
        self.spin_num_grupos.bind("<KeyRelease>", self.cambiarTotalClasificacion)

        self.etiq_num_jug_grp = Label(
            self.cell6, text="Numero Jugadores x Grupo:", font=("calligraphic", 12)
        )
        self.spin_num_gruposj = Entry(
            self.cell6,
            textvariable=self.num_grup_jugadores,
            validate="key",
        )

        self.etiq_rondas = Label(
            self.rowrondas, text="Eliminatorias:", font=("calligraphic", 12)
        )
        self.etiq_tipo_elim = Label(
            self.cell7, text="Tipo eliminatoria:", font=("calligraphic", 12)
        )
        self.radio_tipo_elim_1 = Radiobutton(
            self.cell7,
            text="Llave A",
            variable=self.tipo_eliminatoria,
            value="A",
            command=None,
        )
        self.radio_tipo_elim_2 = Radiobutton(
            self.cell7,
            text="Llave A y B",
            variable=self.tipo_eliminatoria,
            value="AB",
            command=None,
        )
        self.etiq_jug_elim = Label(
            self.cell8, text="Cuantos clasifican (llave A):", font=("calligraphic", 12)
        )
        self.radio_jug_elim_1 = Radiobutton(
            self.cell8,
            text="2",
            variable=self.jug_eliminatoria,
            value="2",
            command=self.cambiarTotalClasificacion,
        )
        self.radio_jug_elim_2 = Radiobutton(
            self.cell8,
            text="3",
            variable=self.jug_eliminatoria,
            value="3",
            command=self.cambiarTotalClasificacion,
        )
        self.etiq_total_clas = Label(
            self.cell8, textvariable=self.total_clasifican, font=("calligraphic", 12)
        )

        self.etiq_sorteo_elim = Label(
            self.cell9, text="Sorteo:", font=("calligraphic", 12)
        )
        self.radio_sorteo_elim_1 = Radiobutton(
            self.cell9,
            text="Por orden ranking",
            variable=self.sorteo_eliminatoria,
            value="Orden",
            command=None,
        )
        self.radio_sorteo_elim_2 = Radiobutton(
            self.cell9,
            text="Aleatorio",
            variable=self.sorteo_eliminatoria,
            value="Aleatorio",
            command=None,
        )

        self.etiq_todos_los_puestos = Label(
            self.cell10, text="Se juegan todos los puestos?", font=("calligraphic", 12)
        )
        self.radio_todos_los_puestos_1 = Radiobutton(
            self.cell10,
            text="Si",
            variable=self.todos_clasifican,
            value="Si",
            command=None,
        )
        self.radio_todos_los_puestos_2 = Radiobutton(
            self.cell10,
            text="No",
            variable=self.todos_clasifican,
            value="No",
            command=None,
        )

        self.etiq_dir = Label(
            self.row7,
            text="Excel se guardara en la carpeta:",
            font=("calligraphic", 12),
        )
        self.dir_label = Label(
            self.row7,
            textvariable=self.directory,
            foreground="black",
            background="white",
            borderwidth=5,
            anchor="e",
        )

        self.boton_atras = Button(
            self.row_buttons, text="Atras", command=self.movePreviousPage
        )
        self.boton_reset = Button(self.row_buttons, text="Reset", command=None)
        self.change_dir = Button(
            self.row_buttons, text="Cambiar Carpeta", command=self.changeDir
        )
        self.boton_add_players = Button(
            self.row_buttons, text="Add Cab Series", command=self.addPlayers
        )

        self.rowdescription.pack(side=TOP, fill=BOTH, padx=10, pady=5)

        self.row1.pack(side=TOP, fill=BOTH, padx=10, pady=5)
        self.row2.pack(side=TOP, fill=BOTH, padx=10, pady=5)
        self.row3.pack(side=TOP, fill=BOTH, padx=10, pady=5)
        self.rowgrupos.pack(side=TOP, fill=BOTH, padx=10, pady=5)
        self.row4.pack(side=TOP, fill=BOTH, padx=10, pady=5)
        self.rowrondas.pack(side=TOP, fill=BOTH, padx=10, pady=5)
        self.row5.pack(side=TOP, fill=BOTH, padx=10, pady=5)
        self.row6.pack(side=TOP, fill=BOTH, padx=10, pady=5)

        self.row7.pack(side=TOP, fill=BOTH, padx=10, pady=5)

        self.cell1.pack(side=LEFT, fill=BOTH, padx=10, pady=5)
        self.cell2.pack(side=LEFT, padx=10, pady=5)
        self.cell3.pack(side=LEFT, fill=BOTH, padx=10, pady=5)
        self.cell4.pack(side=LEFT, fill=BOTH, padx=10, pady=5)

        self.cell5.pack(side=LEFT, fill=BOTH, padx=10, pady=5)
        self.cell6.pack(side=LEFT, fill=BOTH, padx=10, pady=5)

        self.cell7.pack(side=LEFT, fill=BOTH, padx=10, pady=5)
        self.cell8.pack(side=LEFT, fill=BOTH, padx=10, pady=5)
        self.cell9.pack(side=LEFT, fill=BOTH, padx=10, pady=5)
        self.cell10.pack(side=LEFT, fill=BOTH, padx=10, pady=5)

        self.etiq_desc.pack(side=LEFT, padx=10, pady=5)
        self.etiq_fecha_torneo.pack(side=LEFT, padx=10, pady=5)
        self.calendario_torneo.pack(side=LEFT, padx=20, pady=5)
        self.etiq_nombre_torneo.pack(side=LEFT, padx=10, pady=5)
        self.entry_nombre_torneo.pack(side=LEFT, padx=20, pady=5)
        self.etiq_num_jug.pack(side=LEFT, padx=10, pady=5)
        self.entry_num_jug.pack(side=LEFT, padx=20, pady=5)

        self.etiq_tipo_torneo.pack(side=LEFT, padx=10, pady=5, anchor=CENTER)
        self.radio_tipo_1.pack(side=LEFT, padx=10, pady=5)
        self.radio_tipo_2.pack(side=LEFT, padx=10, pady=5)
        self.radio_tipo_3.pack(side=LEFT, padx=10, pady=5)
        self.etiq_nivel_torneo.pack(side=LEFT, padx=10, pady=5, anchor=CENTER)
        self.radio_nivel_1.pack(side=LEFT, padx=10, pady=5)
        self.radio_nivel_2.pack(side=LEFT, padx=10, pady=5)
        self.radio_nivel_3.pack(side=LEFT, padx=10, pady=5)
        self.radio_nivel_4.pack(side=LEFT, padx=10, pady=5)

        self.etiq_grp.pack(side=LEFT, padx=10, pady=5)
        self.etiq_num_grupos.pack(side=LEFT, padx=10, pady=5)
        self.spin_num_grupos.pack(side=LEFT, padx=20, pady=5)
        self.etiq_num_jug_grp.pack(side=LEFT, padx=10, pady=5)
        self.spin_num_gruposj.pack(side=LEFT, padx=20, pady=5)

        self.etiq_rondas.pack(side=LEFT, padx=10, pady=5)
        self.etiq_tipo_elim.pack(side=LEFT, padx=10, pady=5, anchor=CENTER)
        self.radio_tipo_elim_1.pack(side=LEFT, padx=10, pady=5)
        self.radio_tipo_elim_2.pack(side=LEFT, padx=10, pady=5)
        self.etiq_jug_elim.pack(side=LEFT, padx=10, pady=5, anchor=CENTER)
        self.radio_jug_elim_1.pack(side=LEFT, padx=10, pady=5)
        self.radio_jug_elim_2.pack(side=LEFT, padx=10, pady=5)
        self.etiq_total_clas.pack(side=LEFT, padx=10, pady=5, anchor=CENTER)

        self.etiq_sorteo_elim.pack(side=LEFT, padx=10, pady=5, anchor=CENTER)
        self.radio_sorteo_elim_1.pack(side=LEFT, padx=10, pady=5)
        self.radio_sorteo_elim_2.pack(side=LEFT, padx=10, pady=5)

        self.etiq_todos_los_puestos.pack(side=LEFT, padx=10, pady=5, anchor=CENTER)
        self.radio_todos_los_puestos_1.pack(side=LEFT, padx=10, pady=5)
        self.radio_todos_los_puestos_2.pack(side=LEFT, padx=10, pady=5)

        # self.cell400.pack(side=LEFT, fill=BOTH, expand=TRUE, padx=10, pady=5)
        # self.cell500.pack(side=LEFT, fill=BOTH, expand=TRUE, padx=10, pady=5)

        self.etiq_dir.pack(side=LEFT, padx=20, pady=5)
        self.dir_label.pack(side=LEFT, padx=20, pady=5)

        self.change_dir.pack(side=LEFT, padx=10, pady=10)
        self.boton_add_players.pack(side=LEFT, fill=Y, padx=10, pady=10)
        self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)

    def cambiarTotalClasificacion(self, event=None):
        if only_numbers(self.num_grup.get()):
            clasifican = self.jug_eliminatoria.get()
            grupos = self.num_grup.get()
            self.total_clasifican.set(
                "Total Clasifican: {total}".format(total=int(clasifican) * int(grupos))
            )
        else:

            self.errMensajes(
                "¡Las casillas de numero de jugadores, grupos y jugadores por grupos solo aceptan numeros!"
            )

    def changeDir(self):
        dir = filedialog.askdirectory()
        self.directory.set(dir)

    def addPlayers(self):
        if not (
            only_numbers(self.num_jug.get())
            and only_numbers(self.num_grup.get())
            and only_numbers(self.num_grup_jugadores.get())
        ):
            self.errMensajes(
                "¡Las casillas de numero de jugadores, grupos y jugadores por grupos solo aceptan numeros!"
            )
        elif self.nombre_torneo.get() == "":
            self.errMensajes("¡Tienes que introducir un nombre al torneo!")
        else:
            num_jug = int(self.num_jug.get())
            num_grup = int(self.num_grup.get())
            num_grup_jugadores = int(self.num_grup_jugadores.get())
            self.fecha_torneo = self.calendario_torneo.get_date()

            if num_jug < 6:
                self.errMensajes("¡Tiene que haber al menos 6 jugadores!")
            elif (num_grup_jugadores * num_grup - (num_grup_jugadores - 1)) > num_jug:
                self.errMensajes(
                    "¡Demasiados grupos para tan pocos jugadores, para estos grupos {grup} con minimo de {min} necesitas almenos {total}. Baja cantidad de grupos!".format(
                        grup=num_grup,
                        min=num_grup_jugadores,
                        total=(
                            num_grup_jugadores * num_grup - (num_grup_jugadores - 1)
                        ),
                    ),
                    7000,
                )
            elif (num_grup_jugadores * num_grup) < num_jug:
                self.errMensajes(
                    "¡No puede haber mas jugadores {jug} que el maximo de jugadores {total}!".format(
                        jug=num_jug, total=num_grup_jugadores * num_grup
                    )
                )
            else:
                self.destroyFrame()
                self.defineBasics()
                try:
                    self.master.cur.execute(
                        """SELECT player.rowid,player.nombre,player.apellido,player.segapellido,
                        player.mote,player.puntuacion,club.nombre 
                        FROM player INNER JOIN club ON club.rowid = player.club_id order by player.puntuacion DESC;"""
                    )
                    self.data = self.master.cur.fetchall()
                    self.jug_totals.set(
                        "Jugadores totales {total}".format(total=len(self.data))
                    )
                except sqlerr as er:
                    messagebox.showerror(
                        "Error", "Ha habido un error durante la obtencion de equipos"
                    )
                    print(er)
                    print(er.sqlite_errorcode)  # Prints 275
                    print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK
                self.logo_ctm = Label(
                    self.master, image=self.master.ctmimagen, anchor="center"
                )
                self.boton_atras = Button(
                    self.row_buttons, text="Atras", command=self.movePreviousPage
                )
                self.boton_crear = Button(
                    self.row_buttons, text="Crear Torneo", command=self.crearTorneo
                )
                self.main_row = Frame(self.master)
                self.cell_col1 = Frame(self.main_row)
                self.cell_col2 = Frame(self.main_row)
                self.cell_col3 = Frame(self.main_row)

                self.style = ttk.Style()
                self.style.theme_use("default")
                self.style.configure(
                    "Treeview",
                    background="#D3D3D3",
                    foreground="black",
                    rowheight=25,
                    fieldbackground="#D3D3D3",
                )
                self.style.map("Treeview", background=[("selected", "blue")])

                self.tree_scroll_Y = Scrollbar(self.cell_col1, orient="vertical")
                self.tree_scroll_Y.pack(side=RIGHT, fill=Y)
                self.tree_scroll_X = Scrollbar(self.cell_col1, orient="horizontal")
                self.tree_scroll_X.pack(side=BOTTOM, fill=X)

                self.my_tree = ttk.Treeview(
                    self.cell_col1,
                    yscrollcommand=self.tree_scroll_Y.set,
                    xscrollcommand=self.tree_scroll_X.set,
                )
                # self.my_tree.configure(selectmode="browse")
                self.tree_scroll_Y.config(command=self.my_tree.yview)
                self.tree_scroll_X.config(command=self.my_tree.xview)
                self.my_tree["columns"] = (
                    "ID",
                    "Nombre",
                    "Apellido",
                    "SegApellido",
                    "Puntuacion",
                )
                self.my_tree.column("#0", width=0, stretch=NO)
                self.my_tree.column("ID", anchor=CENTER, stretch=False, width=25)
                self.my_tree.column("Nombre", anchor=W, stretch=False, width=75)
                self.my_tree.column("Apellido", anchor=W, stretch=False, width=75)
                self.my_tree.column("SegApellido", anchor=W, stretch=False, width=75)
                self.my_tree.column(
                    "Puntuacion", anchor=CENTER, stretch=False, width=50
                )

                self.my_tree.heading("#0", text="", anchor=W)
                self.my_tree.heading("ID", text="ID", anchor=CENTER)
                self.my_tree.heading("Nombre", text="Nombre", anchor=W)
                self.my_tree.heading("Apellido", text="Apellido", anchor=W)
                self.my_tree.heading("SegApellido", text="SegApellido", anchor=W)
                self.my_tree.heading("Puntuacion", text="Puntuacion", anchor=W)

                # Create striped row tags
                self.my_tree.tag_configure("oddrow", background="white")
                self.my_tree.tag_configure("evenrow", background="lightblue")

                self.etic_jug_total = Label(
                    self.cell_col1, textvariable=self.jug_totals
                )
                global count
                for record in self.data:
                    if count % 2 == 0:
                        self.my_tree.insert(
                            parent="",
                            index="end",
                            iid=count,
                            text="",
                            values=(
                                record[0],
                                record[1],
                                record[2],
                                record[3],
                                record[5],
                            ),
                            tags=("evenrow",),
                        )
                    else:
                        self.my_tree.insert(
                            parent="",
                            index="end",
                            iid=count,
                            text="",
                            values=(
                                record[0],
                                record[1],
                                record[2],
                                record[3],
                                record[5],
                            ),
                            tags=("oddrow",),
                        )

                    count += 1
                self.boton_add_players = Button(
                    self.cell_col2, text="Añadir", command=self.addMany
                )
                self.boton_remove_players = Button(
                    self.cell_col2, text="Quitar", command=self.removeMany
                )

                self.style2 = ttk.Style()
                self.style2.theme_use("default")
                self.style2.configure(
                    "Treeview",
                    background="#D3D3D3",
                    foreground="black",
                    rowheight=25,
                    fieldbackground="#D3D3D3",
                )
                self.style2.map("Treeview", background=[("selected", "blue")])

                self.tree_scroll2_Y = Scrollbar(self.cell_col3, orient="vertical")
                self.tree_scroll2_Y.pack(side=RIGHT, fill=Y)
                self.tree_scroll2_X = Scrollbar(self.cell_col3, orient="horizontal")
                self.tree_scroll2_X.pack(side=BOTTOM, fill=X)

                self.my_tree2 = ttk.Treeview(
                    self.cell_col3,
                    yscrollcommand=self.tree_scroll2_Y.set,
                    xscrollcommand=self.tree_scroll2_X.set,
                )
                # self.my_tree.configure(selectmode="browse")
                self.tree_scroll2_Y.config(command=self.my_tree2.yview)
                self.tree_scroll2_X.config(command=self.my_tree2.xview)
                self.my_tree2["columns"] = (
                    "ID",
                    "Nombre",
                    "Apellido",
                    "SegApellido",
                    "Puntuacion",
                )
                self.my_tree2.column("#0", width=0, stretch=NO)
                self.my_tree2.column("ID", anchor=CENTER, stretch=False, width=25)
                self.my_tree2.column("Nombre", anchor=W, stretch=False, width=75)
                self.my_tree2.column("Apellido", anchor=W, stretch=False, width=75)
                self.my_tree2.column("SegApellido", anchor=W, stretch=False, width=75)
                self.my_tree2.column(
                    "Puntuacion", anchor=CENTER, stretch=False, width=50
                )

                self.my_tree2.heading("#0", text="", anchor=W)
                self.my_tree2.heading("ID", text="ID", anchor=CENTER)
                self.my_tree2.heading("Nombre", text="Nombre", anchor=W)
                self.my_tree2.heading("Apellido", text="Apellido", anchor=W)
                self.my_tree2.heading("SegApellido", text="SegApellido", anchor=W)
                self.my_tree2.heading("Puntuacion", text="Puntuacion", anchor=W)

                # Create striped row tags
                self.my_tree2.tag_configure("oddrow", background="white")
                self.my_tree2.tag_configure("evenrow", background="lightblue")
                self.etic_jug_eleg = Label(self.cell_col3, textvariable=self.jug_eleg)

                self.main_row.pack(side=TOP)
                self.cell_col1.pack(side=LEFT)
                self.my_tree.pack()
                self.etic_jug_total.pack()
                self.cell_col2.pack(side=LEFT, padx=10, pady=5)
                self.boton_add_players.pack(side=TOP)
                self.boton_remove_players.pack(side=TOP)
                self.cell_col3.pack(side=LEFT)
                self.my_tree2.pack()
                self.etic_jug_eleg.pack()
                self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)
                self.boton_crear.pack(side=LEFT, fill=Y, padx=10, pady=10)

    def addMany(self):
        global count
        global count2
        x = self.my_tree.selection()
        for record in x:
            values_selected = self.my_tree.item(record, "values")

            if count2 % 2 == 0:
                self.my_tree2.insert(
                    parent="",
                    index="end",
                    iid=count2,
                    text="",
                    values=(
                        values_selected[0],
                        values_selected[1],
                        values_selected[2],
                        values_selected[3],
                        values_selected[4],
                    ),
                    tags=("evenrow",),
                )
            else:
                self.my_tree2.insert(
                    parent="",
                    index="end",
                    iid=count2,
                    text="",
                    values=(
                        values_selected[0],
                        values_selected[1],
                        values_selected[2],
                        values_selected[3],
                        values_selected[4],
                    ),
                    tags=("oddrow",),
                )

            count2 += 1

            self.my_tree.delete(record)

        self.jug_totals.set(
            "Jugadores totales {total}".format(total=len(self.my_tree.get_children()))
        )
        self.jug_eleg.set(
            "Jugadores elegidos {total}".format(total=len(self.my_tree2.get_children()))
        )

    def removeMany(self):
        global count
        global count2
        x = self.my_tree2.selection()
        for record in x:
            values_selected = self.my_tree2.item(record, "values")

            if count % 2 == 0:
                self.my_tree.insert(
                    parent="",
                    index="end",
                    iid=count,
                    text="",
                    values=(
                        values_selected[0],
                        values_selected[1],
                        values_selected[2],
                        values_selected[3],
                        values_selected[4],
                    ),
                    tags=("evenrow",),
                )
            else:
                self.my_tree.insert(
                    parent="",
                    index="end",
                    iid=count,
                    text="",
                    values=(
                        values_selected[0],
                        values_selected[1],
                        values_selected[2],
                        values_selected[3],
                        values_selected[4],
                    ),
                    tags=("oddrow",),
                )

            count += 1
            self.my_tree2.delete(record)

        self.jug_totals.set(
            "Jugadores totales {total}".format(total=len(self.my_tree.get_children()))
        )
        self.jug_eleg.set(
            "Jugadores elegidos {total}".format(total=len(self.my_tree2.get_children()))
        )

    def crearTorneo(self):
        players = self.my_tree2.get_children()
        if len(players) > int(self.num_jug.get()):
            self.errMensajes(
                "¡No puede haber seleccionados mas jugadores {jug} que el maximo de jugadores {total}!".format(
                    jug=len(players), total=self.num_jug.get()
                )
            )
        elif len(players) < int(self.num_jug.get()):
            self.errMensajes(
                "¡No puede haber seleccionados menos jugadores {jug} que el maximo de jugadores {total}!".format(
                    jug=len(players), total=self.num_jug.get()
                )
            )
        else:
            for player in players:
                item_children = self.my_tree2.item(player, "values")
                self.lplayers.append(item_children)

            self.lplayers.sort(key=lambda a: int(a[4]), reverse=True)
            self.torneo()

    def addToCell(self, sheet, cell, text):

        ws = self.wb[sheet]
        ws[cell] = text

    def torneo(self):

        try:
            tipo_torneo = self.tipo_torneo.get()
            nombre_torneo = self.nombre_torneo.get()
            fecha_torneo = self.fecha_torneo
            nivel_torneo = self.nivel_torneo.get()
            numero_total_inscritos = len(self.lplayers)
            numero_grupos = int(self.num_grup.get())
            numero_jug_por_grupo = int(self.num_grup_jugadores.get())

            # Insertar Torneo en DB

            # Descripcion Basica del Torneo
            self.master.cur.execute(
                """INSERT INTO torneo (
                fecha, 
                nombre,
                num_jug,
                num_grup,
                num_grup_jugadores,
                tipo_torneo,
                nivel_torneo,
                ronda,
                estatus)
                VALUES(?,?,?,?,?,?,?,?,?)""",
                (
                    fecha_torneo,
                    nombre_torneo,
                    numero_total_inscritos,
                    numero_grupos,
                    numero_jug_por_grupo,
                    tipo_torneo,
                    nivel_torneo,
                    Constants.rondas[0],
                    Constants.status[0],
                ),
            )

            self.torneo_id = self.master.cur.lastrowid
            self.master.con.commit()

        # Preparar Excel
        except sqlerr as er:
            messagebox.showerror("Error", "Ha habido un error")
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK

        def prepareExcell():
            tipo_tor = "B1"
            fecha = "B2"
            categoria = "B3"
            inscritos_total = "B4"
            inscritos = list(range(7, 46))
            ws = self.wb["Hoja1"]
            ws[tipo_tor] = tipo_torneo
            ws[fecha] = fecha_torneo
            ws[categoria] = nivel_torneo
            ws[inscritos_total] = len(self.lplayers)
            for player_pos in range(len(self.lplayers)):
                cell = "B{num}".format(num=inscritos[player_pos])
                ws[cell] = (
                    self.lplayers[player_pos][1] + " " + self.lplayers[player_pos][2]
                )

        bundle_dir = getattr(sys, "_MEIPASS", path.abspath(os.path.dirname(__file__)))

        if int(self.num_grup_jugadores.get()) == 3:
            path_to_xls = os.path.abspath(
                os.path.join(
                    bundle_dir, "TorneosXLS", "Planillas para Torneo Interno G3.xlsx"
                )
            )
            self.wb = load_workbook(path_to_xls)
            self.wb.template = True
            prepareExcell()
            self.torneo3()
        elif int(self.num_grup_jugadores.get()) == 4:
            path_to_xls = os.path.abspath(
                os.path.join(
                    bundle_dir, "TorneosXLS", "Planillas para Torneo Interno G4.xlsx"
                )
            )
            self.wb = load_workbook(path_to_xls)
            self.wb.template = True
            prepareExcell()
            self.torneo4()
        elif int(self.num_grup_jugadores.get()) == 5:
            path_to_xls = os.path.abspath(
                os.path.join(
                    bundle_dir, "TorneosXLS", "Planillas para Torneo Interno G5.xlsx"
                )
            )
            self.wb = load_workbook(path_to_xls)
            self.wb.template = True
            prepareExcell()
            self.torneo5()
        else:
            pass

    def torneo3(self):
        ws = self.wb["SORTEO"]
        SORTEO = {
            1: ("C5", "B5", "B6", "B7", "B8"),
            2: ("G5", "F5", "F6", "F7", "F8"),
            3: ("K5", "J5", "J6", "J7", "J8"),
            4: ("O5", "N5", "N6", "N7", "N8"),
            5: ("S5", "R5", "R6", "R7", "R8"),
            6: ("C11", "B11", "B12", "B13", "B14"),
            7: ("G11", "F11", "F12", "F13", "F14"),
            8: ("K11", "J11", "J12", "J13", "J14"),
            9: ("O11", "N11", "N12", "N13", "N14"),
            10: ("S11", "R11", "R12", "R13", "R14"),
            11: ("C17", "B17", "B18", "B19", "B20"),
            12: ("G17", "F17", "F18", "F19", "F20"),
            13: ("K17", "J17", "J18", "J19", "J20"),
            14: ("O17", "N17", "N18", "N19", "N20"),
            15: ("S17", "R17", "R18", "R19", "R20"),
            16: ("C23", "B23", "B24", "B25", "B26"),
            17: ("G23", "F23", "F24", "F25", "F26"),
            18: ("K23", "J23", "J24", "J25", "J26"),
            19: ("O23", "N23", "N24", "N25", "N26"),
            20: ("S23", "R23", "R24", "R25", "R26"),
        }
        matches_order = [[1, 3], [1, 2], [2, 3]]
        self.crearTorneos(ws, SORTEO, matches_order)

    def torneo4(self):
        ws = self.wb["SORTEO"]
        SORTEO = {
            1: ("C5", "B5", "B6", "B7", "B8", "B9"),
            2: ("G5", "F5", "F6", "F7", "F8", "F9"),
            3: ("L5", "K5", "K6", "K7", "K8", "K9"),
            4: ("Q5", "P5", "P6", "P7", "P8", "P9"),
            5: ("C11", "B11", "B12", "B13", "B14", "B15"),
            6: ("G11", "F11", "F12", "F13", "F14", "F15"),
            7: ("L11", "K11", "K12", "K13", "K14", "K15"),
            8: ("Q11", "P11", "P12", "P13", "P14", "P15"),
            10: ("C17", "B17", "B18", "B19", "B20", "B21"),
            11: ("G17", "F17", "F18", "F19", "F20", "F21"),
            12: ("L17", "K17", "K18", "K19", "K20", "K21"),
            13: ("Q17", "P17", "P18", "P19", "P20", "P21"),
        }
        matches_order = [[1, 3], [2, 4], [1, 2], [3, 4], [1, 4], [2, 3]]
        self.crearTorneos(ws, SORTEO, matches_order)

    def torneo5(self):
        ws = self.wb["SORTEO"]
        SORTEO = {
            1: ("C5", "B5", "B6", "B7", "B8", "B9", "B10"),
            2: ("G5", "F5", "F6", "F7", "F8", "F9", "F10"),
            3: ("K5", "J5", "J6", "J7", "J8", "J9", "J10"),
            4: ("O5", "N5", "N6", "N7", "N8", "N9", "N10"),
            5: ("C12", "B12", "B13", "B14", "B15", "B16", "B17"),
            6: ("G12", "F12", "F13", "F14", "F15", "F16", "F17"),
            7: ("K12", "J12", "J13", "J14", "J15", "J16", "J17"),
            8: ("O12", "N12", "N13", "N14", "N15", "N16", "N17"),
            9: ("C19", "B19", "B20", "B21", "B22", "B23", "B24"),
            10: ("G19", "F19", "F20", "F21", "F22", "F23", "F24"),
        }
        matches_order = [
            [5, 2],
            [4, 3],
            [1, 3],
            [5, 4],
            [2, 4],
            [1, 5],
            [3, 5],
            [2, 1],
            [4, 1],
            [3, 2],
        ]
        self.crearTorneos(ws, SORTEO, matches_order)

    def crearTorneos(self, ws, SORTEO, MATCHES_ORDER):
        grupos_id = []
        grupos_y_jug = {}

        # Crear los grupos
        try:
            for grupo_num in range(1, int(self.num_grup.get()) + 1):

                self.master.cur.execute(
                    """INSERT INTO grupo (
                    torneo_id, 
                    grupo,
                    estatus)
                    VALUES(?,?,?)""",
                    (
                        self.torneo_id,
                        grupo_num,
                        Constants.status[0],
                    ),
                )
                grupo_id = self.master.cur.lastrowid
                self.master.con.commit()
                grupos_id.append(grupo_id)
                grupos_y_jug[grupo_id] = []
            # Preparar Cada partido Individual
            row = 0
            player = 0
            reverse = 0
            puest_clas = 1
            position = 2
        # Preparar Excel
        except sqlerr as er:
            messagebox.showerror("Error", "Ha habido un error creando el grupo")
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK

        try:
            for num_grp in range(1, int(self.num_grup_jugadores.get()) + 1):
                for grp in range(1, int(self.num_grup.get()) + 1):
                    ws[SORTEO[grp][0]] = "Mesa {num}".format(num=grp)

                    if len(self.lplayers) <= player:
                        break
                    else:
                        if row % 2 == 0:
                            self.addToCell(
                                "SORTEO",
                                SORTEO[grp][position],
                                self.lplayers[player][1]
                                + " "
                                + self.lplayers[player][2],
                            )
                            self.master.cur.execute(
                                """INSERT INTO grupo_clas (
                                grupo_id, 
                                jug_id,
                                posicion,
                                estatus)
                                VALUES(?,?,?,?)""",
                                (
                                    grupos_id[grp - 1],
                                    self.lplayers[player][0],
                                    puest_clas,
                                    Constants.status[0],
                                ),
                            )
                            grupos_y_jug[grupos_id[grp - 1]].append(
                                self.lplayers[player][0]
                            )
                        else:
                            self.addToCell(
                                "SORTEO",
                                SORTEO[int(self.num_grup.get()) - reverse][position],
                                self.lplayers[player][1]
                                + " "
                                + self.lplayers[player][2],
                            )
                            self.master.cur.execute(
                                """INSERT INTO grupo_clas (
                                grupo_id, 
                                jug_id,
                                posicion,
                                estatus)
                                VALUES(?,?,?,?)""",
                                (
                                    grupos_id[int(self.num_grup.get()) - reverse - 1],
                                    self.lplayers[player][0],
                                    puest_clas,
                                    Constants.status[0],
                                ),
                            )
                            grupos_y_jug[
                                grupos_id[int(self.num_grup.get()) - reverse - 1]
                            ].append(self.lplayers[player][0])
                            reverse = reverse + 1

                    player = player + 1
                row = row + 1
                position = position + 1
                puest_clas = puest_clas + 1
                reverse = 0
            # Preparar Excel
        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error creando las clasificacion de grupo"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK

        # Crear Los partidos aqui
        try:
            match_query = """Insert into partido
                            (fecha,
                            torneo_id,
                            grupo_id,
                            jug_uno_id,
                            jug_dos_id,
                            estatus)
                            VALUES (?,?,?,?,?,?)
                            """
            for grupo_id in grupos_id:
                for emparejamiento in MATCHES_ORDER:
                    if emparejamiento[0] - 1 < len(
                        grupos_y_jug[grupo_id]
                    ) and emparejamiento[1] - 1 < len(grupos_y_jug[grupo_id]):
                        jug_1 = grupos_y_jug[grupo_id][emparejamiento[0] - 1]
                        jug_2 = grupos_y_jug[grupo_id][emparejamiento[1] - 1]
                        part_data = [
                            self.fecha_torneo,
                            self.torneo_id,
                            grupo_id,
                            jug_1,
                            jug_2,
                            Constants.status[0],
                        ]
                        self.master.cur.execute(match_query, part_data)
                    else:
                        print("Este partido no se puede hacer porque un jugador falta")
            sql_update_query = """Update torneo set
                    grupos_creados = ?
                    where rowid = ?
                    """
            self.master.cur.execute(sql_update_query, (Constants.si, self.torneo_id))
            self.master.con.commit()
            self.wb.save(
                os.path.join(
                    self.directory.get(),
                    "Torneo_{grps}_{jugxgrp}_{tipo}_{nivel}_{fecha}.xls".format(
                        grps=int(self.num_grup.get()),
                        jugxgrp=int(self.num_grup_jugadores.get()),
                        tipo=self.tipo_torneo.get(),
                        nivel=self.nivel_torneo.get(),
                        fecha=self.fecha_torneo,
                    ),
                )
            )
            messagebox.showinfo("CREADO", "Torneo se ha creado satisfactoriamente!")
            Torneo(self.master, self.torneo_id, TorneoMenu.TorneoList)
        # Preparar Excel
        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error creando los partidos individuales"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK
