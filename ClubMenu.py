from sqlite3 import Error as sqlerr
from tkinter import (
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
    Label,
    Scrollbar,
    StringVar,
    W,
    Y,
    messagebox,
    ttk,
)

from MainFrame import MainFrame


class ClubMenu(MainFrame):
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
        self.boton_equipos = Button(
            self.row1,
            text="Lista Equipos",
            command=lambda: ClubList(self.master, ClubMenu),
        )
        self.etiq_equipos = Label(self.row1, text="Ver Lista de Equipos")
        self.boton_add = Button(
            self.row2,
            text="Añadir",
            command=lambda: ClubAdd(self.master, ClubMenu),
        )
        self.etiq_add = Label(self.row2, text="Añadir un equipo nuevo")

        self.row1.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row2.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row3.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row4.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.boton_equipos.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_equipos.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        self.boton_add.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_add.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        # self.boton_edit.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        # self.etiq_edit.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        # self.boton_delete.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        # self.etiq_delete.pack(side=LEFT, expand=TRUE, padx=20, pady=5)

        self.boton_atras.pack(side=RIGHT, fill=Y, padx=10, pady=10)


class ClubAdd(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        self.nombre = StringVar(value="Libre")
        self.ciudad = StringVar(value="Castellon de la Plana")
        self.row1 = Frame(self.master)
        self.cell1 = Frame(self.row1)
        self.cell2 = Frame(self.row1)

        self.boton_atras = Button(
            self.row_buttons, text="Atras", command=self.movePreviousPage
        )
        self.boton_guardar = Button(
            self.row_buttons, text="Guardar", command=self.insertClub
        )

        self.etiq_nombre = Label(self.cell1, text="Nombre Club")
        self.entry_nombre = Entry(
            self.cell1,
            textvariable=self.nombre,
        )
        self.etiq_ciudad = Label(self.cell2, text="Ciudad")
        self.entry_ciudad = Entry(
            self.cell2,
            textvariable=self.ciudad,
        )

        self.row1.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)

        self.cell1.pack(side=LEFT, fill=Y, anchor=W, padx=10, pady=5)
        self.cell2.pack(side=LEFT, fill=Y, anchor=W, padx=10, pady=5)

        self.etiq_nombre.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.entry_nombre.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.etiq_ciudad.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.entry_ciudad.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)

        self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)
        self.boton_guardar.pack(side=RIGHT, fill=Y, padx=10, pady=10)

    def insertClub(self):
        try:
            self.master.cur.execute(
                "INSERT INTO club (nombre, ciudad)VALUES(?,?)",
                (self.nombre.get(), self.ciudad.get()),
            )
            self.master.con.commit()
            messagebox.showinfo("Guardado", "Club se ha guardado correctamente")
            self.entry_nombre.delete(0, END)
            self.entry_ciudad.delete(0, END)

        except sqlerr as er:
            if er.sqlite_errorcode == 1555:
                messagebox.showerror("Error", "El club introducido ya existe")
            else:
                messagebox.showerror("Error", "Ha habido un error durante el guardado")
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK


class ClubList(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        try:
            self.master.cur.execute("Select rowid,* from club")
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

        self.tree_scroll = Scrollbar(self.tree_frame)
        self.tree_scroll.pack(side=RIGHT, fill=Y)

        self.my_tree = ttk.Treeview(
            self.tree_frame, yscrollcommand=self.tree_scroll.set
        )
        self.my_tree.pack()
        self.tree_scroll.config(command=self.my_tree.yview)
        self.my_tree["columns"] = ("ID", "Nombre", "Ciudad")
        self.my_tree.column("#0", width=0, stretch=NO)
        self.my_tree.column("ID", anchor=CENTER, width=100)
        self.my_tree.column("Nombre", anchor=W, width=140)
        self.my_tree.column("Ciudad", anchor=W, width=140)

        self.my_tree.heading("#0", text="", anchor=W)
        self.my_tree.heading("ID", text="ID", anchor=CENTER)
        self.my_tree.heading("Nombre", text="Nombre", anchor=W)
        self.my_tree.heading("Ciudad", text="Ciudad", anchor=W)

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
                    values=(record[0], record[1], record[2]),
                    tags=("evenrow",),
                )
            else:
                self.my_tree.insert(
                    parent="",
                    index="end",
                    iid=count,
                    text="",
                    values=(record[0], record[1], record[2]),
                    tags=("oddrow",),
                )

            count += 1

        # self.add_frame = Frame(self.master)
        # self.add_frame.pack(side=RIGHT, pady=20)
        self.column_actions.pack(side=LEFT, padx=10, pady=5)
        self.row_actions1.pack(side=TOP, fill=Y, padx=10, pady=20)
        self.row_actions2.pack(side=TOP, padx=10, pady=20)
        # Labels
        self.nl = Label(self.row_actions1, text="Nombre")
        self.nl.grid(row=0, column=0)

        self.tl = Label(self.row_actions1, text="Ciudad")
        self.tl.grid(row=0, column=2)

        # Entry boxes
        self.name_box = Entry(self.row_actions1)
        self.name_box.grid(row=1, column=0)

        self.city_box = Entry(self.row_actions1)
        self.city_box.grid(row=1, column=2)

        self.my_tree.bind("<ButtonRelease-1>", self.clicker)

        self.update_button = Button(
            self.row_actions2, text="Actualizar club", command=self.update_record
        )
        self.update_button.pack(pady=10)

        self.remove_many_button = Button(
            self.row_actions2,
            text="Quitar clubs seleccionados",
            command=self.remove_many,
        )
        self.remove_many_button.pack(pady=10)

    # Create Binding Click function
    def clicker(self, e):
        self.select_record()

    def select_record(self):
        # Clear entry boxes
        self.name_box.delete(0, END)
        self.city_box.delete(0, END)

        # Grab record number
        selected = self.my_tree.focus()
        # Grab record values
        self.values_selected = self.my_tree.item(selected, "values")

        # temp_label.config(text=values[0])

        # output to entry boxes
        self.name_box.insert(0, self.values_selected[1])
        self.city_box.insert(0, self.values_selected[2])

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
                    self.name_box.get(),
                    self.city_box.get(),
                ),
            )

            # Clear entry boxes

            sql_update_query = (
                """Update club set nombre = ?, ciudad = ? where rowid = ?"""
            )
            data = (
                self.name_box.get(),
                self.city_box.get(),
                self.values_selected[0],
            )
            self.master.cur.execute(sql_update_query, data)
            self.master.con.commit()
            messagebox.showinfo("Guardado", "Club se ha guardado correctamente")
            self.name_box.delete(0, END)
            self.city_box.delete(0, END)

        except sqlerr as er:
            if er.sqlite_errorcode == 1555:
                messagebox.showerror("Error", "El club introducido ya existe")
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
            mensaje = "Estas seguro que quieres borrar estos clubes:\n"
            for record in x:
                values_selected = self.my_tree.item(record, "values")
                mensaje += "- " + values_selected[1] + "\n"

            answer = messagebox.askquestion("Borrar clubes", mensaje, icon="warning")
            if answer == "yes":
                for record in x:
                    values_selected = self.my_tree.item(record, "values")
                    sql_update_query = """Delete from club where rowid = ?"""
                    data = (values_selected[0],)
                    self.master.cur.execute(sql_update_query, data)
                    self.master.con.commit()
                    self.my_tree.delete(record)

        except sqlerr as er:
            if er.sqlite_errorcode == 1555:
                messagebox.showerror("Error", "El club introducido ya existe")
            else:
                messagebox.showerror("Error", "Ha habido un error durante el guardado")
            print(er)
            print(er.sqlite_errorcode)  # Prints 275
            print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK
