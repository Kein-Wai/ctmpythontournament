from sqlite3 import Error as sqlerr
from tkinter import (
    BOTTOM,
    CENTER,
    END,
    LEFT,
    NO,
    RIGHT,
    TOP,
    TRUE,
    Button,
    Entry,
    Frame,
    IntVar,
    Label,
    S,
    Scrollbar,
    StringVar,
    W,
    X,
    Y,
    messagebox,
    ttk,
)

from MainFrame import MainFrame
from ScrollFrame import ScrollFrame


class PlayerMenu(MainFrame):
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
        self.boton_jugadores = Button(
            self.row1,
            text="Lista Jugadores",
            command=lambda: PlayerList(self.master, PlayerMenu),
        )
        self.etiq_jugadores = Label(self.row1, text="Ver Lista de Jugadores")
        self.boton_add = Button(
            self.row2,
            text="Añadir",
            command=lambda: PlayerAdd(self.master, PlayerMenu),
        )
        self.etiq_add = Label(self.row2, text="Añadir un jugador nuevo")

        self.row1.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row2.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row3.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row4.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.boton_jugadores.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_jugadores.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        self.boton_add.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_add.pack(side=LEFT, expand=TRUE, padx=20, pady=5)

        self.boton_atras.pack(side=RIGHT, fill=Y, padx=10, pady=10)


class PlayerAdd(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        try:
            self.master.cur.execute("Select rowid,* from club")
            self.clubs = self.master.cur.fetchall()
        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion de equipos"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK
        self.nombre = StringVar(value="Pablo")
        self.apellido = StringVar(value="Garcia")
        self.segapellido = StringVar(value="Sanchez")
        self.mote = StringVar(value="Momia")
        self.puntuacion = IntVar(value=1000)
        self.equipo = IntVar(value=1)
        self.row1 = Frame(self.master)

        self.cell1 = Frame(self.row1)
        self.cell2 = Frame(self.row1)
        self.cell3 = Frame(self.row1)
        self.cell4 = ScrollFrame(self.row1)

        self.boton_atras = Button(
            self.row_buttons, text="Atras", command=self.movePreviousPage
        )
        self.boton_guardar = Button(
            self.row_buttons, text="Guardar", command=self.insertPlayer
        )

        self.etiq_nombre = Label(self.cell1, text="Nombre")
        self.entry_nombre = Entry(
            self.cell1,
            textvariable=self.nombre,
        )
        self.etiq_apellido = Label(self.cell2, text="Apellido")
        self.entry_apellido = Entry(
            self.cell2,
            textvariable=self.apellido,
        )
        self.etiq_segapellido = Label(self.cell2, text="Seg Apellido")
        self.entry_segapellido = Entry(
            self.cell2,
            textvariable=self.segapellido,
        )
        self.etiq_mote = Label(self.cell2, text="Mote")
        self.entry_mote = Entry(
            self.cell2,
            textvariable=self.mote,
        )
        self.etiq_puntuacion = Label(self.cell3, text="Puntuacion")
        self.entry_puntuacion = Entry(
            self.cell3,
            textvariable=self.puntuacion,
        )
        self.etiq_equipo = ttk.Label(self.cell4.viewPort, text="Club:")

        self.row1.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)

        self.cell1.pack(side=LEFT, fill=Y, anchor=W, padx=10, pady=5)
        self.cell2.pack(side=LEFT, fill=Y, anchor=W, padx=10, pady=5)
        self.cell3.pack(side=LEFT, fill=Y, anchor=W, padx=10, pady=5)
        self.cell4.pack(side=LEFT, fill=Y, anchor=W, padx=10, pady=5)

        self.etiq_nombre.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.entry_nombre.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.etiq_apellido.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.entry_apellido.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.etiq_segapellido.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.entry_segapellido.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.etiq_mote.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.entry_mote.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.etiq_puntuacion.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.entry_puntuacion.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)

        self.etiq_equipo.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        for club in self.clubs:
            radio_opt = ttk.Radiobutton(
                self.cell4.viewPort,
                text=club[1],
                variable=self.equipo,
                value=club[0],
                command=None,
            )
            radio_opt.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)

        self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)
        self.boton_guardar.pack(side=RIGHT, fill=Y, padx=10, pady=10)

    def insertPlayer(self):
        try:
            self.master.cur.execute(
                "INSERT INTO player (nombre, apellido,segapellido,mote,puntuacion,club_id,part_ganados,part_perdidos,set_ganados,set_perdidos,torneos_ganados,ligas_ganadas)VALUES(?,?,?,?,?,?,0,0,0,0,0,0)",
                (
                    self.nombre.get(),
                    self.apellido.get(),
                    self.segapellido.get(),
                    self.mote.get(),
                    self.puntuacion.get(),
                    self.equipo.get(),
                ),
            )
            self.master.con.commit()
            messagebox.showinfo("Guardado", "Jugador se ha guardado correctamente")
            self.entry_nombre.delete(0, END)
            self.entry_apellido.delete(0, END)
            self.entry_segapellido.delete(0, END)
            self.entry_mote.delete(0, END)
            self.entry_puntuacion.delete(0, END)

        except sqlerr as er:
            if er.sqlite_errorcode == 1555 or er.sqlite_errorcode == 2067:
                messagebox.showerror("Error", "El jugador introducido ya existe")

            else:
                messagebox.showerror("Error", "Ha habido un error durante el guardado")
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK


class PlayerList(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        try:
            self.master.cur.execute(
                """SELECT player.rowid,player.nombre,player.apellido,player.segapellido,
                  player.mote,player.puntuacion,club.nombre 
                FROM player INNER JOIN club ON club.rowid = player.club_id;"""
            )
            self.data = self.master.cur.fetchall()
        except sqlerr as er:
            messagebox.showerror(
                "Error", "Ha habido un error durante la obtencion de equipos"
            )
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK

        self.column_actions = Frame(self.master)
        self.row_actions1 = Frame(self.column_actions)
        self.row_actions2 = Frame(self.column_actions)

        self.boton_atras = Button(
            self.row_buttons, text="Atras", command=self.movePreviousPage
        )

        self.tree_frame = Frame(self.master)
        self.tree_frame.pack(side=LEFT, padx=10, pady=20)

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
            "Nombre",
            "Apellido",
            "SegApellido",
            "Mote",
            "Puntuacion",
            "Club",
        )
        self.my_tree.column("#0", width=0, stretch=NO)
        self.my_tree.column("ID", anchor=CENTER, stretch=False, width=25)
        self.my_tree.column("Nombre", anchor=W, stretch=False, width=75)
        self.my_tree.column("Apellido", anchor=W, stretch=False, width=75)
        self.my_tree.column("SegApellido", anchor=W, stretch=False, width=75)
        self.my_tree.column("Mote", anchor=W, stretch=False, width=75)
        self.my_tree.column("Puntuacion", anchor=CENTER, stretch=False, width=50)
        self.my_tree.column("Club", anchor=W, stretch=False, width=100)

        self.my_tree.heading("#0", text="", anchor=W)
        self.my_tree.heading("ID", text="ID", anchor=CENTER)
        self.my_tree.heading("Nombre", text="Nombre", anchor=W)
        self.my_tree.heading("Apellido", text="Apellido", anchor=W)
        self.my_tree.heading("SegApellido", text="SegApellido", anchor=W)
        self.my_tree.heading("Mote", text="Mote", anchor=W)
        self.my_tree.heading("Puntuacion", text="Puntuacion", anchor=W)
        self.my_tree.heading("Club", text="Club", anchor=W)

        self.row_buttons.pack(side=BOTTOM, anchor=S, fill=Y, padx=10, pady=10)
        self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)
        self.boton_salir.pack(side=RIGHT, fill=Y, padx=10, pady=10)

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
                        record[6],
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
                        record[6],
                    ),
                    tags=("oddrow",),
                )

            count += 1

        self.add_frame = Frame(self.master)
        self.add_frame.pack(side=RIGHT, pady=10)
        self.column_actions.pack(side=LEFT, padx=10, pady=5)
        self.row_actions1.pack(side=TOP, fill=X, padx=10, pady=10, anchor="w")
        self.row_actions2.pack(side=BOTTOM, fill=X, padx=10, pady=10, anchor="w")
        # Labels
        self.nl = Label(self.row_actions1, text="Nombre")
        self.nl.grid(row=0, column=0)

        self.tl = Label(self.row_actions1, text="Apellido")
        self.tl.grid(row=1, column=0)

        self.al = Label(self.row_actions1, text="Seg Apellido")
        self.al.grid(row=2, column=0)

        self.ml = Label(self.row_actions1, text="Mote")
        self.ml.grid(row=3, column=0)

        self.pl = Label(self.row_actions1, text="Puntuacion")
        self.pl.grid(row=4, column=0)

        # Entry boxes
        self.nombre_box = Entry(self.row_actions1)
        self.nombre_box.grid(row=0, column=1)

        self.ape_box = Entry(self.row_actions1)
        self.ape_box.grid(row=1, column=1)

        self.segape_box = Entry(self.row_actions1)
        self.segape_box.grid(row=2, column=1)

        self.mote_box = Entry(self.row_actions1)
        self.mote_box.grid(row=3, column=1)

        self.punt_box = Entry(self.row_actions1)
        self.punt_box.grid(row=4, column=1)

        self.my_tree.bind("<ButtonRelease-1>", self.clicker)

        self.update_button = Button(
            self.row_actions2, text="Actualizar jugador", command=self.update_record
        )
        self.update_button.pack(pady=10)

        self.remove_many_button = Button(
            self.row_actions2,
            text="Quitar jugadores seleccionados",
            command=self.remove_many,
        )
        self.remove_many_button.pack(pady=10)

        # Create Binding Click function

    def clicker(self, e):
        self.select_record()

    def select_record(self):
        # Clear entry boxes
        self.nombre_box.delete(0, END)
        self.ape_box.delete(0, END)
        self.segape_box.delete(0, END)
        self.mote_box.delete(0, END)
        self.punt_box.delete(0, END)

        # Grab record number
        selected = self.my_tree.focus()
        # Grab record values
        self.values_selected = self.my_tree.item(selected, "values")
        # print(self.values_selected)

        # temp_label.config(text=values[0])

        # output to entry boxes
        self.nombre_box.insert(0, self.values_selected[1])
        self.ape_box.insert(0, self.values_selected[2])
        self.segape_box.insert(0, self.values_selected[3])
        self.mote_box.insert(0, self.values_selected[4])
        self.punt_box.insert(0, self.values_selected[5])

    # Save updated record
    def update_record(self):

        try:
            # Grab record number
            selected = self.my_tree.focus()
            self.values_selected = self.my_tree.item(selected, "values")
            # output to entry boxes
            # Save new data
            self.my_tree.item(
                selected,
                text="",
                values=(
                    self.values_selected[0],
                    self.nombre_box.get(),
                    self.ape_box.get(),
                    self.segape_box.get(),
                    self.mote_box.get(),
                    self.punt_box.get(),
                    self.values_selected[6],
                ),
            )

            # Clear entry boxes

            sql_update_query = """Update player set nombre = ?, apellido = ?,segapellido = ?,
                 mote = ?, puntuacion=? where rowid = ?"""
            data = (
                self.nombre_box.get(),
                self.ape_box.get(),
                self.segape_box.get(),
                self.mote_box.get(),
                self.punt_box.get(),
                self.values_selected[0],
            )
            self.master.cur.execute(sql_update_query, data)
            self.master.con.commit()
            messagebox.showinfo("Guardado", "Jugador se ha guardado correctamente")
            self.nombre_box.delete(0, END)
            self.ape_box.delete(0, END)
            self.segape_box.delete(0, END)
            self.mote_box.delete(0, END)
            self.punt_box.delete(0, END)

        except sqlerr as er:
            if er.sqlite_errorcode == 1555:
                messagebox.showerror("Error", "El jugador introducido ya existe")
            else:
                messagebox.showerror("Error", "Ha habido un error durante el guardado")
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK

    # Remove one selected
    def remove_one(self):
        x = self.my_tree.selection()[0]
        self.my_tree.delete(x)

    # Remove many selected
    def remove_many(self):
        try:
            x = self.my_tree.selection()
            mensaje = "Estas seguro que quieres borrar estos jugadores:\n"
            for record in x:
                values_selected = self.my_tree.item(record, "values")
                mensaje += "- " + values_selected[1] + " " + values_selected[2] + "\n"

            answer = messagebox.askquestion("Borrar Jugadores", mensaje, icon="warning")
            if answer == "yes":
                for record in x:
                    values_selected = self.my_tree.item(record, "values")
                    sql_update_query = """Delete from player where rowid = ?"""
                    data = (values_selected[0],)
                    self.master.cur.execute(sql_update_query, data)
                    self.master.con.commit()
                    self.my_tree.delete(record)

        except sqlerr as er:
            if er.sqlite_errorcode == 1555:
                messagebox.showerror("Error", "El jugador introducido ya existe")
            else:
                messagebox.showerror("Error", "Ha habido un error durante el borrado")
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK
