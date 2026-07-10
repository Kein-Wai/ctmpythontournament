import time
from sqlite3 import Error as sqlerr
from tkinter import (
    BOTTOM,
    CENTER,
    LEFT,
    NO,
    RIGHT,
    TOP,
    Button,
    Entry,
    Frame,
    IntVar,
    Label,
    Scrollbar,
    StringVar,
    W,
    X,
    Y,
    messagebox,
    ttk,
)

from tkcalendar import DateEntry

import Constants
from MainFrame import MainFrame


def only_numbers(char):
    return char.replace(".", "0", 1).isdigit()


class Partidos(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        try:
            self.master.cur.execute(
                """SELECT partido.rowid,
                    partido.fecha,
                    torneo.nombre,
                    grupo.grupo,
                    eliminatoria.ronda, 
                    liga.nombre,
                    player_uno.nombre,
                    player_uno.apellido,
                    player_dos.nombre,
                    player_dos.apellido,
                    set_ganados_jug_uno,
                    set_ganados_jug_dos,
                    player_ganador.nombre,
                    player_ganador.apellido,
                    partido.estatus
                  FROM partido 
                  LEFT JOIN torneo ON torneo.rowid = partido.torneo_id 
                  LEFT JOIN grupo ON grupo.rowid = partido.grupo_id
                  LEFT JOIN eliminatoria ON eliminatoria.rowid = partido.eliminatoria_id
                  LEFT JOIN liga on liga.rowid = partido.liga_id
                  LEFT JOIN player as player_uno on player_uno.rowid = partido.jug_uno_id
                  LEFT JOIN player as player_dos on player_dos.rowid = partido.jug_dos_id
                  LEFT JOIN player as player_ganador on player_ganador.rowid = partido.ganador_id ORDER BY
                    partido.fecha DESC;"""
            )
            self.data = self.master.cur.fetchall()
        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion de partidos"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK

        self.column_actions = Frame(self.master)

        self.boton_atras = Button(
            self.row_buttons, text="Atras", command=self.movePreviousPage
        )
        self.boton_actualizar = Button(
            self.column_actions,
            text="Actualizar Resultado",
            command=self.goToUpdate,
        )
        self.boton_add = Button(
            self.column_actions,
            text="Añadir Partido Suelto",
            command=lambda: PartidoNew(self.master, Partidos),
        )

        self.tree_frame = Frame(self.master)
        self.tree_frame.pack(side=TOP, padx=10, pady=20)
        self.column_actions.pack(side=TOP, padx=10, pady=20)
        self.boton_actualizar.pack(side=LEFT, padx=10, pady=20)
        self.boton_add.pack(side=LEFT, padx=10, pady=20)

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

        self.tree_scroll_Y = Scrollbar(self.tree_frame, orient="vertical")
        self.tree_scroll_Y.pack(side=RIGHT, fill=Y)
        self.tree_scroll_X = Scrollbar(self.tree_frame, orient="horizontal")
        self.tree_scroll_X.pack(side=BOTTOM, fill=X)

        self.my_tree = ttk.Treeview(
            self.tree_frame,
            yscrollcommand=self.tree_scroll_Y.set,
            xscrollcommand=self.tree_scroll_X.set,
        )
        # self.my_tree.configure(selectmode="browse")
        self.my_tree.pack()
        self.tree_scroll_Y.config(command=self.my_tree.yview)
        self.tree_scroll_X.config(command=self.my_tree.xview)
        self.my_tree["columns"] = (
            "ID",
            "Fecha",
            "Torneo",
            "Grupo",
            "Eliminatoria",
            "Liga",
            "Jug 1",
            "Jug 1 Set",
            "Jug 2",
            "Jug 2 Set",
            "Ganador",
            "Estado",
        )
        self.my_tree.column("#0", width=0, stretch=NO)
        self.my_tree.column("ID", anchor=CENTER, stretch=False, width=25)
        self.my_tree.column("Fecha", anchor=W, stretch=False, width=50)
        self.my_tree.column("Torneo", anchor=W, stretch=False, width=50)
        self.my_tree.column("Grupo", anchor=W, stretch=False, width=50)
        self.my_tree.column("Eliminatoria", anchor=W, stretch=False, width=75)
        self.my_tree.column("Liga", anchor=CENTER, stretch=False, width=50)
        self.my_tree.column("Jug 1", anchor=W, stretch=False, width=100)
        self.my_tree.column("Jug 1 Set", anchor=W, stretch=False, width=25)
        self.my_tree.column("Jug 2", anchor=W, stretch=False, width=100)
        self.my_tree.column("Jug 2 Set", anchor=W, stretch=False, width=25)
        self.my_tree.column("Ganador", anchor=W, stretch=False, width=100)
        self.my_tree.column("Estado", anchor=W, stretch=False, width=75)

        self.my_tree.heading("#0", text="", anchor=W)
        self.my_tree.heading("ID", text="ID", anchor=CENTER)
        self.my_tree.heading("Fecha", text="Fecha", anchor=W)
        self.my_tree.heading("Torneo", text="Torneo", anchor=W)
        self.my_tree.heading("Grupo", text="Grupo", anchor=W)
        self.my_tree.heading("Eliminatoria", text="Eliminatoria", anchor=W)
        self.my_tree.heading("Liga", text="Liga", anchor=W)
        self.my_tree.heading("Jug 1", text="Jug 1", anchor=W)
        self.my_tree.heading("Jug 1 Set", text="Sets", anchor=W)
        self.my_tree.heading("Jug 2", text="Jug 2", anchor=W)
        self.my_tree.heading("Jug 2 Set", text="Sets", anchor=W)
        self.my_tree.heading("Ganador", text="Ganador", anchor=W)
        self.my_tree.heading("Estado", text="Estado", anchor=W)

        self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)

        # Create striped row tags
        self.my_tree.tag_configure("oddrow", background="white")
        self.my_tree.tag_configure("evenrow", background="lightblue")

        global count
        count = 0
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
                        record[4],
                        record[5],
                        "{n} {a}".format(n=record[6], a=record[7]),
                        record[10],
                        "{n} {a}".format(n=record[8], a=record[9]),
                        record[11],
                        "{n} {a}".format(n=record[12], a=record[13]),
                        record[14],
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
                        record[4],
                        record[5],
                        "{n} {a}".format(n=record[6], a=record[7]),
                        record[10],
                        "{n} {a}".format(n=record[8], a=record[9]),
                        record[11],
                        "{n} {a}".format(n=record[12], a=record[13]),
                        record[14],
                    ),
                    tags=("oddrow",),
                )

            count += 1
        self.my_tree.bind("<ButtonRelease-1>", self.clicker)

    # Create Binding Click function
    def clicker(self, e):
        self.select_record()

    def select_record(self):

        # Grab record number
        selected = self.my_tree.focus()
        # Grab record values
        self.values_selected = self.my_tree.item(selected, "values")
        if self.values_selected[11] == Constants.status[1]:
            self.boton_actualizar.config(state="disabled")
        else:
            self.boton_actualizar.config(state="active")

    def goToUpdate(self):
        selected = self.my_tree.focus()
        # Grab record values
        self.values_selected = self.my_tree.item(selected, "values")
        if selected:
            PartidoUpdate(
                self.master,
                None,
                None,
                None,
                self.values_selected[0],
                None,
                None,
                None,
                None,
                Partidos,
            ),


class PartidoNew(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        self.jugador1 = StringVar(value="")
        self.jugador2 = StringVar(value="")
        self.jug1_id = None
        self.jug2_id = None
        try:
            self.master.cur.execute(
                """SELECT player.rowid,player.nombre,player.apellido,player.segapellido,
                player.mote,player.puntuacion,club.nombre 
                FROM player INNER JOIN club ON club.rowid = player.club_id;"""
            )
            self.data = self.master.cur.fetchall()
        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion de jugadores"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK
        self.fecha_torneo = None
        now = time.localtime()

        self.row1 = Frame(self.master)
        self.row2 = Frame(self.master)
        self.row3 = Frame(self.master)

        self.cell1 = Frame(self.row1)
        self.cell_col1 = Frame(self.row2)
        self.cell_col2 = Frame(self.row2)
        self.etiq_fecha_torneo = Label(self.cell1, text="Fecha Partido:")
        self.calendario_torneo = DateEntry(
            self.cell1,
            selectmode="day",
            year=now.tm_year,
            month=now.tm_mon,
            day=now.tm_mday,
        )

        self.boton_atras = Button(
            self.row_buttons, text="Atras", command=self.movePreviousPage
        )
        self.elegir_button = Button(
            self.cell_col2, text="Elegir Jugador", command=self.actualizarPlayer
        )

        self.add_result_button = Button(
            self.cell_col2,
            text="Añadir Resultado",
            command=lambda: PartidoUpdate(
                self.master,
                self.calendario_torneo.get_date(),
                self.jug1_id,
                self.jug2_id,
                None,
                None,
                None,
                None,
                None,
                Partidos,
            ),
            state="disabled",
        )
        self.etiq_jug_1 = Label(self.row3, text="Jugador 1:")
        self.entry_jug_1 = Label(self.row3, textvariable=self.jugador1)
        self.etiq_jug_2 = Label(self.row3, text="Jugador 2:")
        self.entry_jug_2 = Label(self.row3, textvariable=self.jugador2)

        self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)

        self.row1.pack(side=TOP, padx=10, pady=5)
        self.cell1.pack(side=LEFT, padx=10, pady=5)
        self.etiq_fecha_torneo.pack(side=TOP, padx=10, pady=5)
        self.calendario_torneo.pack(side=TOP, padx=20, pady=5)
        self.fecha_torneo = self.calendario_torneo.get_date()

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
        self.my_tree.column("Puntuacion", anchor=CENTER, stretch=False, width=50)

        self.my_tree.heading("#0", text="", anchor=W)
        self.my_tree.heading("ID", text="ID", anchor=CENTER)
        self.my_tree.heading("Nombre", text="Nombre", anchor=W)
        self.my_tree.heading("Apellido", text="Apellido", anchor=W)
        self.my_tree.heading("SegApellido", text="SegApellido", anchor=W)
        self.my_tree.heading("Puntuacion", text="Puntuacion", anchor=W)

        # Create striped row tags
        self.my_tree.tag_configure("oddrow", background="white")
        self.my_tree.tag_configure("evenrow", background="lightblue")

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

        self.row1.pack(side=TOP)
        self.cell1.pack(side=LEFT)
        self.etiq_fecha_torneo.pack(side=TOP, padx=10, pady=5)
        self.calendario_torneo.pack(side=TOP, padx=20, pady=5)
        self.cell_col1.pack(side=LEFT)
        self.cell_col2.pack(side=LEFT)
        self.elegir_button.pack(side=LEFT)
        self.add_result_button.pack(side=LEFT)
        self.row2.pack(side=TOP)
        self.row3.pack(side=TOP)
        self.etiq_jug_1.pack(side=LEFT)
        self.entry_jug_1.pack(side=LEFT)
        self.etiq_jug_2.pack(side=LEFT)
        self.entry_jug_2.pack(side=LEFT)
        self.my_tree.configure(selectmode="browse")

        self.my_tree.pack()

    def actualizarPlayer(self):
        selected = self.my_tree.focus()
        # Grab record values
        self.values_selected = self.my_tree.item(selected, "values")
        if self.jugador1.get() == "":
            self.jugador1.set(
                "{Nombre} {Apellido}".format(
                    Nombre=self.values_selected[1], Apellido=self.values_selected[2]
                )
            )
            self.jug1_id = self.values_selected[0]
            self.my_tree.delete(selected)
        elif self.jugador1.get() != "" and self.jugador2.get() == "":
            self.jugador2.set(
                "{Nombre} {Apellido}".format(
                    Nombre=self.values_selected[1], Apellido=self.values_selected[2]
                )
            )
            self.jug2_id = self.values_selected[0]
            self.my_tree.delete(selected)
        else:
            messagebox.showerror("Error", "Ya hay dos jugadores elegidos!")
        if self.jug1_id and self.jug2_id:
            self.add_result_button.config(state="active")


class PartidoUpdate(MainFrame):
    def __init__(
        self,
        container,
        fecha=None,
        jug1_id=None,
        jug2_id=None,
        partido_id=None,
        torneo_id=None,
        grupo_id=None,
        eliminatoria_id=None,
        liga_id=None,
        previous_page=None,
    ):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        self.validation = self.register(only_numbers)
        self.partido_id = partido_id
        self.fecha = fecha
        self.torneo_id = torneo_id
        self.grupo_id = grupo_id
        self.eliminatoria_id = eliminatoria_id
        self.liga_id = liga_id
        self.jug1_id = jug1_id
        self.jug2_id = jug2_id
        self.sets_player1 = []
        self.sets_player2 = []

        try:
            if partido_id:
                self.master.cur.execute(
                    """SELECT rowid, * from partido where rowid={id};""".format(
                        id=partido_id
                    )
                )
                self.partido = self.master.cur.fetchone()
                self.jug1_id = self.partido[6]
                self.jug2_id = self.partido[7]

            self.master.cur.execute(
                """SELECT rowid, * from player where rowid={id};""".format(
                    id=self.jug1_id
                )
            )
            self.jug1 = self.master.cur.fetchone()
            self.master.cur.execute(
                """SELECT rowid, * from player where rowid={id};""".format(
                    id=self.jug2_id
                )
            )
            self.jug2 = self.master.cur.fetchone()

        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion del partido"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK
        if partido_id and self.partido:
            for n in range(8, 22):
                if n % 2 == 0:
                    self.sets_player1.append(IntVar(value=self.partido[n]))
                else:
                    self.sets_player2.append(IntVar(value=self.partido[n]))
        else:
            for n in range(0, 7):
                self.sets_player1.append(IntVar(value=0))
                self.sets_player2.append(IntVar(value=0))
        self.row_main = Frame(self.master)
        self.row_actions = Frame(self.master)

        if self.torneo_id:
            self.boton_atras = Button(
                self.row_buttons,
                text="Atras",
                command=lambda: self.movePreviousPage(self.torneo_id),
            )
        else:
            self.boton_atras = Button(
                self.row_buttons, text="Atras", command=self.movePreviousPage
            )
        self.boton_update = Button(
            self.row_actions,
            text="Actualizar Partido",
            command=self.partidoSave,
        )
        self.boton_close = Button(
            self.row_actions,
            text="Terminar Partido",
            command=self.partidoClose,
        )
        self.etiq_sets = []
        for n in range(0, 7):
            self.etiq_sets.append(
                Label(self.row_main, text="SET {num}".format(num=n + 1))
            )

        self.etiq_player1 = Label(
            self.row_main,
            text="{nombre} {apellido}".format(
                nombre=self.jug1[1], apellido=self.jug1[2]
            ),
        )
        self.etiq_player2 = Label(
            self.row_main,
            text="{nombre} {apellido}".format(
                nombre=self.jug2[1], apellido=self.jug2[2]
            ),
        )
        self.entries_player1 = []
        self.entries_player2 = []
        for n in range(0, 7):
            self.entries_player1.append(
                Entry(
                    self.row_main,
                    width=10,
                    textvariable=self.sets_player1[n],
                    validate="key",
                    validatecommand=(self.validation, "%S"),
                )
            )
            self.entries_player2.append(
                Entry(
                    self.row_main,
                    width=10,
                    textvariable=self.sets_player2[n],
                    validate="key",
                    validatecommand=(self.validation, "%S"),
                )
            )

        self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)
        self.row_main.pack(side=TOP, padx=10, pady=10)
        self.row_actions.pack(side=TOP, padx=10, pady=10)
        for n in range(0, 7):
            self.etiq_sets[n].grid(row=0, column=5 + n, pady=2)
        self.etiq_player1.grid(row=1, column=0)
        self.etiq_player2.grid(row=2, column=0)
        for n in range(0, 7):
            self.entries_player1[n].grid(row=1, column=5 + n, pady=2)
            self.entries_player2[n].grid(row=2, column=5 + n, pady=2)
        self.boton_update.pack(side=LEFT, padx=10, pady=10)
        self.boton_close.pack(side=LEFT, padx=10, pady=10)

    def partidoSave(self):
        resultado = calculoSets(self.sets_player1, self.sets_player2)
        if resultado[0] == 401 or resultado[0] == 402:
            messagebox.showerror(
                "Error", "Hay un error en el set: {n}".format(n=resultado[1] + 1)
            )
        else:
            try:
                data = []
                if self.partido_id:
                    sql_update_query = """Update partido set 
                    set_uno_jug_uno = ?,
                    set_uno_jug_dos = ?,
                    set_dos_jug_uno = ?,
                    set_dos_jug_dos = ?,
                    set_tres_jug_uno = ?,
                    set_tres_jug_dos = ?,
                    set_cuatro_jug_uno = ?,
                    set_cuatro_jug_dos = ?,
                    set_cinco_jug_uno = ?,
                    set_cinco_jug_dos = ?,
                    set_seis_jug_uno = ?,
                    set_seis_jug_dos = ?,
                    set_siete_jug_uno = ?,
                    set_siete_jug_dos= ?,
                    set_ganados_jug_uno = ?,
                    set_ganados_jug_dos = ?
                    where rowid = ?
                    """
                    for n in range(0, 7):
                        data.append(self.sets_player1[n].get())
                        data.append(self.sets_player2[n].get())
                    data.append(resultado[0])
                    data.append(resultado[1])
                    data.append(self.partido_id)
                    self.master.cur.execute(sql_update_query, data)
                    self.master.con.commit()
                else:
                    data = [
                        self.fecha,
                        self.torneo_id,
                        self.grupo_id,
                        self.eliminatoria_id,
                        self.liga_id,
                        self.jug1_id,
                        self.jug2_id,
                    ]
                    sql_update_query = """Insert into partido 
                    (fecha, 
                    torneo_id, 
                    grupo_id, 
                    eliminatoria_id,
                    liga_id,
                    jug_uno_id,
                    jug_dos_id,
                    set_uno_jug_uno,
                    set_uno_jug_dos,
                    set_dos_jug_uno,
                    set_dos_jug_dos,
                    set_tres_jug_uno,
                    set_tres_jug_dos,
                    set_cuatro_jug_uno,
                    set_cuatro_jug_dos,
                    set_cinco_jug_uno,
                    set_cinco_jug_dos,
                    set_seis_jug_uno,
                    set_seis_jug_dos,
                    set_siete_jug_uno,
                    set_siete_jug_dos,
                    estatus) 
                    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                    """
                    for n in range(0, 7):
                        data.append(self.sets_player1[n].get())
                        data.append(self.sets_player2[n].get())
                    data.append("Abierto")
                    self.master.cur.execute(sql_update_query, data)
                    self.partido_id = self.master.cur.lastrowid
                    self.master.con.commit()
                messagebox.showinfo(
                    "Actualizado", "El partido se actualizado correctamente!"
                )

            except sqlerr as er:
                messagebox.showerror(
                    "Error", "Ha habido un error durante la actualizacion del resultado"
                )
                print(er)
                print(er.sqlite_errorcode)  # Prints 275
                print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK

    def partidoClose(self):
        mensaje = """Estas seguro que quieres cerrar el partido con el siguiente resultado? """  #
        for n in range(0, 7):
            mensaje += (
                str(self.sets_player1[n].get())
                + " - "
                + str(self.sets_player2[n].get())
                + " / "
            )
        answer = messagebox.askquestion("Cerrar partido", mensaje, icon="warning")
        if answer == "yes":
            resultado = calculoSets(self.sets_player1, self.sets_player2)
            if resultado[0] == 401 or resultado[0] == 402:
                messagebox.showerror(
                    "Error", "Hay un error en el set: {n}".format(n=resultado[1] + 1)
                )
            else:
                ganador_y_perdedor = calculoGanador(self.jug1, self.jug2, resultado)

                puntuacion_dif = calculoPuntaje(ganador_y_perdedor)
                try:
                    data = []
                    # Es Partido de Grupo
                    if self.torneo_id and self.grupo_id:
                        partidoGrupo(
                            self.grupo_id,
                            ganador_y_perdedor,
                            resultado,
                            self.master.con,
                            self.master.cur,
                        )
                    # Partido ya existia
                    if self.partido_id:
                        sql_update_query = """Update partido set
                        set_uno_jug_uno = ?,
                        set_uno_jug_dos = ?,
                        set_dos_jug_uno = ?,
                        set_dos_jug_dos = ?,
                        set_tres_jug_uno = ?,
                        set_tres_jug_dos = ?,
                        set_cuatro_jug_uno = ?,
                        set_cuatro_jug_dos = ?,
                        set_cinco_jug_uno = ?,
                        set_cinco_jug_dos = ?,
                        set_seis_jug_uno = ?,
                        set_seis_jug_dos = ?,
                        set_siete_jug_uno = ?,
                        set_siete_jug_dos= ?,
                        set_ganados_jug_uno = ?,
                        set_ganados_jug_dos = ?,
                        ganador_id = ?,
                        estatus = ?
                        where rowid = ?
                        """
                        for n in range(0, 7):
                            data.append(self.sets_player1[n].get())
                            data.append(self.sets_player2[n].get())
                        data.append(resultado[0])
                        data.append(resultado[1])
                        data.append(ganador_y_perdedor[0][0])
                        data.append(Constants.status[1])
                        data.append(self.partido_id)
                        self.master.cur.execute(sql_update_query, data)
                        self.master.con.commit()
                    else:
                        # Partido es Nuevo y suelto
                        data = [
                            self.fecha,
                            self.torneo_id,
                            self.grupo_id,
                            self.eliminatoria_id,
                            self.liga_id,
                            self.jug1_id,
                            self.jug2_id,
                        ]
                        sql_update_query = """Insert into partido
                        (fecha,
                        torneo_id,
                        grupo_id,
                        eliminatoria_id,
                        liga_id,
                        jug_uno_id,
                        jug_dos_id,
                        set_uno_jug_uno,
                        set_uno_jug_dos,
                        set_dos_jug_uno,
                        set_dos_jug_dos,
                        set_tres_jug_uno,
                        set_tres_jug_dos,
                        set_cuatro_jug_uno,
                        set_cuatro_jug_dos,
                        set_cinco_jug_uno,
                        set_cinco_jug_dos,
                        set_seis_jug_uno,
                        set_seis_jug_dos,
                        set_siete_jug_uno,
                        set_siete_jug_dos,
                        set_ganados_jug_uno,
                        set_ganados_jug_dos,
                        ganador_id,
                        estatus)
                        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                        """

                        for n in range(0, 7):
                            data.append(self.sets_player1[n].get())
                            data.append(self.sets_player2[n].get())
                        data.append(resultado[0])
                        data.append(resultado[1])
                        data.append(ganador_y_perdedor[0][0])
                        data.append(Constants.status[1])
                        self.master.cur.execute(sql_update_query, data)
                        self.partido_id = self.master.cur.lastrowid
                        self.master.con.commit()
                        # Comprobar los sets, los resultados, etc
                        # Comprobar ganador y perdedor
                        # Actualizar partido

                    # Player Ganador actualiza stats
                    sql_update_query = """Update player set
                    puntuacion = ?,
                    part_ganados = ?,
                    part_perdidos = ?,
                    set_ganados = ?,
                    set_perdidos = ? 
                    where rowid = ?
                    """
                    data_gan = []
                    data_gan.append(ganador_y_perdedor[0][6] + puntuacion_dif)
                    data_gan.append(ganador_y_perdedor[0][7] + 1)
                    data_gan.append(ganador_y_perdedor[0][8])
                    data_gan.append(ganador_y_perdedor[0][9] + resultado[0])
                    data_gan.append(ganador_y_perdedor[0][10] + resultado[1])
                    data_gan.append(ganador_y_perdedor[0][0])
                    # Player Perdedor actualiza stats
                    data_per = []
                    if self.torneo_id and self.grupo_id:
                        data_per.append(ganador_y_perdedor[1][6] - puntuacion_dif - 2)
                    else:
                        data_per.append(ganador_y_perdedor[1][6] - puntuacion_dif)
                    data_per.append(ganador_y_perdedor[1][7])
                    data_per.append(ganador_y_perdedor[1][8] + 1)
                    data_per.append(ganador_y_perdedor[1][9] + resultado[1])
                    data_per.append(ganador_y_perdedor[1][10] + resultado[0])
                    data_per.append(ganador_y_perdedor[1][0])
                    # Actualizar estadisticas jugadores
                    self.master.cur.execute(sql_update_query, data_gan)
                    self.master.cur.execute(sql_update_query, data_per)
                    self.master.con.commit()
                    messagebox.showinfo(
                        "Completado", "El partido se completado correctamente!"
                    )
                    if self.torneo_id:
                        self.movePreviousPage(self.torneo_id)
                    else:
                        self.movePreviousPage(None, True)

                    # Actualizar torneo/grupo/eliminatoria/liga
                except sqlerr as er:
                    messagebox.showerror(
                        "Error", "Ha habido un error durante la insercion del resultado"
                    )
                    print(er)
                    print(er.sqlite_errorcode)  # Prints 275
                    print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK


def partidoGrupo(grupo_id, ganador_y_perdedor, resultados, con, cur):
    update_query = """Update grupo_clas set 
                    partidos_ganados = ?,
                    partidos_perdidos = ?,
                    set_ganados = ?,
                    set_perdidos = ?,
                    puntos_ganados = ?,
                    puntos_perdidos = ?,
                    puntos_clas = ?
                    where grupo_id = ? and jug_id=?
                    """
    try:
        cur.execute(
            """
                SELECT rowid, * from grupo_clas
                    where grupo_id={id} and jug_id={jug1} or jug_id={jug2}""".format(
                id=grupo_id,
                jug1=ganador_y_perdedor[0][0],
                jug2=ganador_y_perdedor[1][0],
            )
        )
        data = cur.fetchall()
        for player in data:
            values = []
            if player[2] == ganador_y_perdedor[0][0]:
                values.append(player[3] + 1)
                values.append(player[4])
                values.append(player[5] + resultados[0])
                values.append(player[6] + resultados[1])
                values.append(player[7] + ganador_y_perdedor[2])
                values.append(player[8] + ganador_y_perdedor[3])
                values.append(player[9] + 2)
                values.append(grupo_id)
                values.append(ganador_y_perdedor[0][0])
                cur.execute(update_query, values)
            elif player[2] == ganador_y_perdedor[1][0]:
                values.append(player[3])
                values.append(player[4] + 1)
                values.append(player[5] + resultados[1])
                values.append(player[6] + resultados[0])
                values.append(player[7] + ganador_y_perdedor[3])
                values.append(player[8] + ganador_y_perdedor[2])
                values.append(player[9])
                values.append(grupo_id)
                values.append(ganador_y_perdedor[1][0])
                cur.execute(update_query, values)
        con.commit()

    except sqlerr as er:
        messagebox.showerror(
            "Error", "Ha habido un error durante la insercion del resultado"
        )
        print(er)
        print(er.sqlite_errorcode)  # Prints 275
        print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK


def calculoPuntaje(jugadores):
    diferencia = jugadores[0][6] - jugadores[1][6]
    if 0 <= abs(diferencia) <= 24:
        if diferencia < 0:
            return 10
        else:
            return 10
    elif 25 <= abs(diferencia) <= 49:
        if diferencia < 0:
            return 12
        else:
            return 9
    elif 50 <= abs(diferencia) <= 99:
        if diferencia < 0:
            return 14
        else:
            return 8
    elif 100 <= abs(diferencia) <= 149:
        if diferencia < 0:
            return 16
        else:
            return 7
    elif 150 <= abs(diferencia) <= 199:
        if diferencia < 0:
            return 18
        else:
            return 6

    elif 200 <= abs(diferencia) <= 299:
        if diferencia < 0:
            return 20
        else:
            return 5

    elif 300 <= abs(diferencia) <= 399:
        if diferencia < 0:
            return 22
        else:
            return 4
    elif 400 <= abs(diferencia) <= 499:
        if diferencia < 0:
            return 24
        else:
            return 3
    elif 500 <= abs(diferencia) <= 749:
        if diferencia < 0:
            return 26
        else:
            return 2
    elif abs(diferencia) >= 750:
        if diferencia < 0:
            return 28
        else:
            return 1


def calculoSets(sets_jug1, sets_jug2):
    sets_gan1 = 0
    sets_gan2 = 0
    punt_gan1 = 0
    punt_gan2 = 0
    for n in range(0, 7):
        j1 = sets_jug1[n].get()
        j2 = sets_jug2[n].get()
        if (j1 != 0 or j2 != 0) and j1 < 11 and j2 < 11:
            return [401, n]
        elif j1 > 11 or j2 > 11:
            if j1 > j2 and (j1 - j2) == 2:
                sets_gan1 += 1
            elif j1 < j2 and (j2 - j1) == 2:
                sets_gan2 += 1
            else:
                return [402, n]
        elif j1 == 11 or j2 == 11:
            if j1 > j2 and (j1 - j2) >= 2:
                sets_gan1 += 1
            elif j1 < j2 and (j2 - j1) >= 2:
                sets_gan2 += 1

        punt_gan1 += j1
        punt_gan2 += j2

    return [sets_gan1, sets_gan2, punt_gan1, punt_gan2]


def calculoGanador(jug1, jug2, resultado):
    if resultado[0] > resultado[1]:
        return [jug1, jug2, resultado[2], resultado[3]]
    else:
        return [jug2, jug1, resultado[3], resultado[2]]


class PartidoShow(MainFrame):
    def __init__(
        self,
        container,
        fecha=None,
        jug1_id=None,
        jug2_id=None,
        partido_id=None,
        torneo_id=None,
        grupo_id=None,
        eliminatoria_id=None,
        liga_id=None,
        previous_page=None,
    ):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        self.validation = self.register(only_numbers)
        self.partido_id = partido_id
        self.fecha = fecha
        self.torneo_id = torneo_id
        self.grupo_id = grupo_id
        self.eliminatoria_id = eliminatoria_id
        self.liga_id = liga_id
        self.jug1_id = jug1_id
        self.jug2_id = jug2_id
        self.sets_player1 = []
        self.sets_player2 = []

        try:
            if partido_id:
                self.master.cur.execute(
                    """SELECT rowid, * from partido where rowid={id};""".format(
                        id=partido_id
                    )
                )
                self.partido = self.master.cur.fetchone()
                self.jug1_id = self.partido[6]
                self.jug2_id = self.partido[7]

            self.master.cur.execute(
                """SELECT rowid, * from player where rowid={id};""".format(
                    id=self.jug1_id
                )
            )
            self.jug1 = self.master.cur.fetchone()
            self.master.cur.execute(
                """SELECT rowid, * from player where rowid={id};""".format(
                    id=self.jug2_id
                )
            )
            self.jug2 = self.master.cur.fetchone()

        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion del partido"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK
        if partido_id and self.partido:
            for n in range(8, 22):
                if n % 2 == 0:
                    self.sets_player1.append(IntVar(value=self.partido[n]))
                else:
                    self.sets_player2.append(IntVar(value=self.partido[n]))
        else:
            for n in range(0, 7):
                self.sets_player1.append(IntVar(value=0))
                self.sets_player2.append(IntVar(value=0))
        self.row_main = Frame(self.master)
        self.row_actions = Frame(self.master)

        if self.torneo_id:
            self.boton_atras = Button(
                self.row_buttons,
                text="Atras",
                command=lambda: self.movePreviousPage(self.torneo_id),
            )
        else:
            self.boton_atras = Button(
                self.row_buttons, text="Atras", command=self.movePreviousPage
            )

        self.etiq_sets = []
        for n in range(0, 7):
            self.etiq_sets.append(
                Label(self.row_main, text="SET {num}".format(num=n + 1))
            )

        self.etiq_player1 = Label(
            self.row_main,
            text="{nombre} {apellido}".format(
                nombre=self.jug1[1], apellido=self.jug1[2]
            ),
        )
        self.etiq_player2 = Label(
            self.row_main,
            text="{nombre} {apellido}".format(
                nombre=self.jug2[1], apellido=self.jug2[2]
            ),
        )
        self.entries_player1 = []
        self.entries_player2 = []
        for n in range(0, 7):
            self.entries_player1.append(
                Entry(
                    self.row_main,
                    width=10,
                    textvariable=self.sets_player1[n],
                    validate="key",
                    validatecommand=(self.validation, "%S"),
                    state="disabled",
                )
            )
            self.entries_player2.append(
                Entry(
                    self.row_main,
                    width=10,
                    textvariable=self.sets_player2[n],
                    validate="key",
                    validatecommand=(self.validation, "%S"),
                    state="disabled",
                )
            )

        self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)
        self.row_main.pack(side=TOP, padx=10, pady=10)
        self.row_actions.pack(side=TOP, padx=10, pady=10)
        for n in range(0, 7):
            self.etiq_sets[n].grid(row=0, column=5 + n, pady=2)
        self.etiq_player1.grid(row=1, column=0)
        self.etiq_player2.grid(row=2, column=0)
        for n in range(0, 7):
            self.entries_player1[n].grid(row=1, column=5 + n, pady=2)
            self.entries_player2[n].grid(row=2, column=5 + n, pady=2)
