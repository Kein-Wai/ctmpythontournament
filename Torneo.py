from sqlite3 import Error as sqlerr
from tkinter import (
    BOTTOM,
    CENTER,
    LEFT,
    NO,
    RIGHT,
    TOP,
    Button,
    Frame,
    Label,
    Scrollbar,
    StringVar,
    W,
    X,
    Y,
    messagebox,
    ttk,
)

import Constants
from MainFrame import MainFrame
from Partidos import PartidoShow, PartidoUpdate

global count
count = 0


class Torneo(MainFrame):
    def __init__(self, container, torneo_id, previous_page=None):
        super().__init__(container, previous_page)
        self.torneo_id = torneo_id
        self.destroyFrame()
        self.defineBasics()
        try:
            self.master.cur.execute(
                """SELECT rowid, *   
                FROM torneo where rowid={id}""".format(
                    id=self.torneo_id
                )
            )
            self.data = self.master.cur.fetchone()
            if (
                self.data[9] == Constants.status[0]
                and self.data[8] == Constants.rondas[0]
            ):
                self.master.cur.execute(
                    """SELECT estatus FROM grupo where torneo_id={id} group by estatus""".format(
                        id=torneo_id
                    )
                )
                grupos_status = self.master.cur.fetchall()
                if (
                    len(grupos_status) == 1
                    and grupos_status[0][0] == Constants.status[1]
                ):
                    sql_update_query = """Update torneo set 
                    ronda = ?
                    where rowid = ?
                    """
                    self.master.cur.execute(
                        sql_update_query, (Constants.rondas[1], torneo_id)
                    )
                    self.master.con.commit()
                    self.master.cur.execute(
                        """SELECT rowid, *   
                        FROM torneo where rowid={id}""".format(
                            id=self.torneo_id
                        )
                    )
                    self.data = self.master.cur.fetchone()
        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion de equipos"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK

        self.row1 = Frame(self.master)
        self.row2 = Frame(self.master)
        self.row3 = Frame(self.master)
        self.row4 = Frame(self.master)
        self.row5 = Frame(self.master)
        self.row6 = Frame(self.master)
        self.row_actions = Frame(self.master)

        self.boton_atras = Button(
            self.row_buttons, text="Atras", command=self.movePreviousPage
        )
        self.lab_fecha = Label(self.row1, text="Fecha:", font=("calligraphic", 12))
        self.val_fecha = Label(self.row1, text=self.data[1])
        self.lab_nombre = Label(
            self.row1, text="Nombre torneo:", font=("calligraphic", 12)
        )
        self.val_nombre = Label(self.row1, text=self.data[2])
        self.lab_num_jug = Label(
            self.row2, text="Jugadores:", font=("calligraphic", 12)
        )
        self.val_num_jug = Label(self.row2, text=self.data[3])
        self.lab_grupos = Label(self.row2, text="Grupos:", font=("calligraphic", 12))
        self.val_grupos = Label(self.row2, text=self.data[4])
        self.lab_jug_grup = Label(
            self.row2,
            text="Jug x Grupos:",
            font=("calligraphic", 12),
        )
        self.val_jug_grup = Label(self.row2, text=self.data[5])
        self.lab_tipo = Label(
            self.row3,
            text="Tipo Torneo:",
            font=("calligraphic", 12),
        )
        self.val_tipo = Label(self.row3, text=self.data[6])
        self.lab_nivel = Label(
            self.row3,
            text="Nivel Torneo:",
            font=("calligraphic", 12),
        )
        self.val_nivel = Label(self.row3, text=self.data[7])

        self.lab_ronda = Label(
            self.row4, text="Actual Ronda:", font=("calligraphic", 12)
        )
        self.val_ronda = Label(self.row4, text=self.data[8])
        self.lab_estatus = Label(self.row4, text="Estatus:", font=("calligraphic", 12))
        self.val_estatus = Label(self.row4, text=self.data[9])

        self.lab_tipo_elim = Label(
            self.row5, text="Eliminatorias:", font=("calligraphic", 12)
        )
        self.val_tipo_elim = Label(
            self.row5, text=Constants.tipo_eliminatoria[self.data[10]]
        )
        self.lab_clasifican = Label(
            self.row5, text="Se clasifican a llave A:", font=("calligraphic", 12)
        )
        self.val_clasifican = Label(self.row5, text=self.data[11])

        self.lab_sorteo_elim = Label(
            self.row6, text="Sorteo:", font=("calligraphic", 12)
        )
        self.val_sorteo_elim = Label(self.row6, text=self.data[12])
        self.lab_todos_pues = Label(
            self.row6, text="Se juegan todos los puestos?:", font=("calligraphic", 12)
        )
        self.val_todos_pues = Label(self.row6, text=self.data[13])

        self.boton_grupos = Button(
            self.row_actions,
            text="Ver Grupos",
            command=lambda: TorneoGrupos(self.master, self.torneo_id, Torneo),
        )

        if self.data[8] == Constants.rondas[1]:
            if self.data[15] == Constants.si:
                self.boton_eliminatorias = Button(
                    self.row_actions,
                    text="Ver Eliminatorias",
                    command=None,
                    state="active",
                )
            else:
                self.boton_eliminatorias = Button(
                    self.row_actions,
                    text="Generar Eliminatorias",
                    command=None,
                    state="active",
                )

        self.row1.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row2.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row3.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)

        self.row5.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row6.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)

        self.row4.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)

        self.row_actions.pack(side=TOP, padx=10, pady=5)

        self.lab_fecha.pack(side=LEFT, padx=10, pady=5)
        self.val_fecha.pack(side=LEFT, padx=10, pady=5)
        self.lab_nombre.pack(side=LEFT, padx=10, pady=5)
        self.val_nombre.pack(side=LEFT, padx=10, pady=5)

        self.lab_num_jug.pack(side=LEFT, padx=10, pady=5)
        self.val_num_jug.pack(side=LEFT, padx=10, pady=5)
        self.lab_grupos.pack(side=LEFT, padx=10, pady=5)
        self.val_grupos.pack(side=LEFT, padx=10, pady=5)
        self.lab_jug_grup.pack(side=LEFT, padx=10, pady=5)
        self.val_jug_grup.pack(side=LEFT, padx=10, pady=5)

        self.lab_tipo.pack(side=LEFT, padx=10, pady=5)
        self.val_tipo.pack(side=LEFT, padx=10, pady=5)
        self.lab_nivel.pack(side=LEFT, padx=10, pady=5)
        self.val_nivel.pack(side=LEFT, padx=10, pady=5)

        self.lab_ronda.pack(side=LEFT, padx=10, pady=5)
        self.val_ronda.pack(side=LEFT, padx=10, pady=5)
        self.lab_estatus.pack(side=LEFT, padx=10, pady=5)
        self.val_estatus.pack(side=LEFT, padx=10, pady=5)

        self.lab_tipo_elim.pack(side=LEFT, padx=10, pady=5)
        self.val_tipo_elim.pack(side=LEFT, padx=10, pady=5)
        self.lab_clasifican.pack(side=LEFT, padx=10, pady=5)
        self.val_clasifican.pack(side=LEFT, padx=10, pady=5)

        self.lab_sorteo_elim.pack(side=LEFT, padx=10, pady=5)
        self.val_sorteo_elim.pack(side=LEFT, padx=10, pady=5)
        self.lab_todos_pues.pack(side=LEFT, padx=10, pady=5)
        self.val_todos_pues.pack(side=LEFT, padx=10, pady=5)

        self.boton_grupos.pack(side=LEFT, padx=10, pady=10)
        if self.data[8] == Constants.rondas[1]:
            self.boton_eliminatorias.pack(side=LEFT, padx=10, pady=10)

        self.boton_atras.pack(side=RIGHT, fill=Y, padx=10, pady=10)

    def generarEliminatorias(self):
        # Coger valores del torneo
        # Dependiendo los valores, cargar una plantilla de eliminatorias acorde
        #
        pass


class TorneoGrupos(MainFrame):
    def __init__(self, container, torneo_id, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        self.torneo_id = torneo_id
        self.grupo_status = StringVar(value="")
        self.data_grupo_clas_selected = None
        self.data_grupo_part_selected = None
        try:
            self.master.cur.execute(
                """SELECT rowid, *   
                FROM grupo where torneo_id={id}""".format(
                    id=self.torneo_id
                )
            )
            self.data = self.master.cur.fetchall()

        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion de torneos"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK

        self.row_grupos = Frame(self.master)
        self.row_grupo_info = Frame(self.master)
        self.col_table = Frame(self.row_grupo_info)
        self.col_res = Frame(self.row_grupo_info)
        self.row_status = Frame(self.master)

        self.buttons_grupos = []

        self.label_status = Label(
            self.master, textvariable=self.grupo_status, anchor="center"
        )
        self.boton_atras = Button(
            self.row_buttons,
            text="Atras",
            command=lambda: self.movePreviousPage(self.torneo_id),
        )
        for grupo in self.data:
            id = grupo[0]
            self.buttons_grupos.append(
                Button(
                    self.row_grupos,
                    text="Grupo {num}".format(num=grupo[2]),
                    command=lambda id=id: self.dataGrupo(id),
                    #
                )
            )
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

        self.tree_scroll_Y = Scrollbar(self.col_table, orient="vertical")
        self.tree_scroll_Y.pack(side=RIGHT, fill=Y)
        self.tree_scroll_X = Scrollbar(self.col_table, orient="horizontal")
        self.tree_scroll_X.pack(side=BOTTOM, fill=X)

        self.my_tree = ttk.Treeview(
            self.col_table,
            yscrollcommand=self.tree_scroll_Y.set,
            xscrollcommand=self.tree_scroll_X.set,
        )
        # self.my_tree.configure(selectmode="browse")
        self.tree_scroll_Y.config(command=self.my_tree.yview)
        self.tree_scroll_X.config(command=self.my_tree.xview)
        self.my_tree["columns"] = (
            "Posicion",
            "Jugador",
            "PartidosG",
            "PartidosP",
            "SetsG",
            "SetsP",
            "PuntosG",
            "PuntosP",
            "Puntuacion",
        )

        self.my_tree.column("#0", width=0, stretch=NO)
        self.my_tree.column("Posicion", anchor=CENTER, stretch=False, width=25)
        self.my_tree.column("Jugador", anchor=W, stretch=False, width=100)
        self.my_tree.column("PartidosG", anchor=W, stretch=False, width=50)
        self.my_tree.column("PartidosP", anchor=W, stretch=False, width=50)
        self.my_tree.column("SetsG", anchor=W, stretch=False, width=50)
        self.my_tree.column("SetsP", anchor=W, stretch=False, width=50)
        self.my_tree.column("PuntosG", anchor=W, stretch=False, width=50)
        self.my_tree.column("PuntosP", anchor=W, stretch=False, width=50)
        self.my_tree.column("Puntuacion", anchor=W, stretch=False, width=50)

        self.my_tree.heading("#0", text="", anchor=W)
        self.my_tree.heading("Posicion", text="ID", anchor=CENTER)
        self.my_tree.heading("Jugador", text="PG", anchor=W)
        self.my_tree.heading("PartidosG", text="PG", anchor=W)
        self.my_tree.heading("PartidosP", text="PP", anchor=W)
        self.my_tree.heading("SetsG", text="SetsG", anchor=W)
        self.my_tree.heading("SetsP", text="SetsP", anchor=W)
        self.my_tree.heading("PuntosG", text="PuntG", anchor=W)
        self.my_tree.heading("PuntosP", text="PuntP", anchor=W)
        self.my_tree.heading("Puntuacion", text="Puntuacion", anchor=W)

        self.my_tree.tag_configure("oddrow", background="white")
        self.my_tree.tag_configure("evenrow", background="lightblue")

        self.row_grupos.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row_grupo_info.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        for button in self.buttons_grupos:
            button.pack(side=LEFT, padx=10, pady=5)
        self.col_table.pack(side=LEFT, padx=10, pady=5)
        self.col_res.pack(side=LEFT, padx=10, pady=5)
        self.row_status.pack(side=TOP, padx=10, pady=5)
        self.label_status.pack(side=LEFT, padx=10, pady=5)
        self.my_tree.pack()
        self.boton_atras.pack(side=RIGHT, fill=Y, padx=10, pady=10)

    def dataGrupo(self, grupo_id):
        for i in self.my_tree.get_children():
            self.my_tree.delete(i)
        for x in self.col_res.winfo_children():
            x.destroy()
        global count
        try:
            self.master.cur.execute(
                """SELECT 
                grupo_clas.posicion,
                player.nombre, 
                player.apellido, 
                grupo_clas.partidos_ganados,
                grupo_clas.partidos_perdidos,
                grupo_clas.set_ganados,
                grupo_clas.set_perdidos,
                grupo_clas.puntos_ganados,
                grupo_clas.puntos_perdidos,
                grupo_clas.puntos_clas
                FROM grupo_clas 
                LEFT JOIN player on grupo_clas.jug_id=player.rowid 
                where grupo_clas.grupo_id={id} 
                order by grupo_clas.puntos_clas DESC,
                grupo_clas.partidos_ganados DESC,
                grupo_clas.partidos_perdidos ASC,
                grupo_clas.set_ganados DESC,
                grupo_clas.set_perdidos ASC,
                grupo_clas.puntos_ganados DESC,
                grupo_clas.puntos_perdidos ASC""".format(
                    id=grupo_id
                )
            )
            self.data_grupo_clas_selected = self.master.cur.fetchall()
            self.master.cur.execute(
                """SELECT estatus FROM grupo where rowid={id}""".format(id=grupo_id)
            )
            grupo_status = self.master.cur.fetchone()
            if grupo_status[0] == Constants.status[0]:
                self.master.cur.execute(
                    """SELECT estatus FROM partido where grupo_id={id} group by estatus""".format(
                        id=grupo_id
                    )
                )
                grupo_partido_status = self.master.cur.fetchall()
                if (
                    len(grupo_partido_status) == 1
                    and grupo_partido_status[0][0] == Constants.status[1]
                ):
                    sql_update_query = """Update grupo set 
                    estatus = ?
                    where rowid = ?
                    """
                    self.master.cur.execute(
                        sql_update_query, (Constants.status[1], grupo_id)
                    )
                    self.master.con.commit()
                    grupo_status = (Constants.status[1],)
            self.grupo_status.set(
                "Estatus del grupo = {estatus}".format(estatus=grupo_status[0])
            )
            count = 0
            for record in self.data_grupo_clas_selected:
                if count % 2 == 0:
                    self.my_tree.insert(
                        parent="",
                        index="end",
                        iid=count,
                        text="",
                        values=(
                            record[0],
                            "{nombre} {apellido}".format(
                                nombre=record[1], apellido=record[2]
                            ),
                            record[3],
                            record[4],
                            record[5],
                            record[6],
                            record[7],
                            record[8],
                            record[9],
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
                            "{nombre} {apellido}".format(
                                nombre=record[1], apellido=record[2]
                            ),
                            record[3],
                            record[4],
                            record[5],
                            record[6],
                            record[7],
                            record[8],
                            record[9],
                        ),
                        tags=("oddrow",),
                    )

                count += 1
        except sqlerr as er:
            print("error 1")
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion de torneos"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK
        try:
            self.master.cur.execute(
                """SELECT partido.rowid,
                    player_uno.nombre,
                    player_uno.apellido,
                    player_dos.nombre,
                    player_dos.apellido,
                    set_ganados_jug_uno,
                    set_ganados_jug_dos,
                    player_ganador.nombre,
                    player_ganador.apellido,
                    partido.grupo_id,
                    grupo.torneo_id,
                    partido.estatus
                  FROM partido
                  LEFT JOIN grupo on grupo_id=grupo.rowid 
                  LEFT JOIN player as player_uno on player_uno.rowid = partido.jug_uno_id
                  LEFT JOIN player as player_dos on player_dos.rowid = partido.jug_dos_id
                  LEFT JOIN player as player_ganador on player_ganador.rowid = partido.ganador_id
                  where partido.grupo_id = {grupo_id} ORDER BY
                    partido.fecha DESC;""".format(
                    grupo_id=grupo_id
                )
            )
            self.data_grupo_part_selected = self.master.cur.fetchall()
            for partido in self.data_grupo_part_selected:
                temp_row = Frame(self.col_res)
                temp_etiq = Label(
                    temp_row,
                    text="{N1} {A1} {S1}/{S2} {N2} {A2}".format(
                        N1=partido[1],
                        A1=partido[2],
                        S1=partido[5],
                        S2=partido[6],
                        N2=partido[3],
                        A2=partido[4],
                    ),
                )
                if partido[11] == Constants.status[1]:
                    temp_button = Button(
                        temp_row,
                        text="Ver Resultado",
                        command=lambda partido=partido: PartidoShow(
                            self.master,
                            None,
                            None,
                            None,
                            partido[0],
                            partido[10],
                            partido[9],
                            None,
                            None,
                            TorneoGrupos,
                        ),
                    )

                else:
                    temp_button = Button(
                        temp_row,
                        text="Actualizar",
                        command=lambda partido=partido: PartidoUpdate(
                            self.master,
                            None,
                            None,
                            None,
                            partido[0],
                            partido[10],
                            partido[9],
                            None,
                            None,
                            TorneoGrupos,
                        ),
                    )
                temp_row.pack(side=TOP)
                temp_etiq.pack(side=LEFT, anchor=W)
                temp_button.pack(side=LEFT, padx=5, pady=5)
        except sqlerr as er:
            print("error 2")
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion de torneos"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK


class TorneoEliminatorias(MainFrame):
    pass
