from sqlite3 import Error as sqlerr
from tkinter import (
    BOTTOM,
    CENTER,
    END,
    LEFT,
    NO,
    RIGHT,
    TOP,
    Button,
    Frame,
    Scrollbar,
    W,
    X,
    Y,
    messagebox,
    ttk,
)

from MainFrame import MainFrame


class Ranking(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        try:
            self.master.cur.execute(
                """SELECT player.rowid,player.nombre,player.apellido,player.segapellido,
                  player.mote,player.puntuacion,club.nombre 
                FROM player INNER JOIN club ON club.rowid = player.club_id ORDER BY
                    player.puntuacion DESC;"""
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
        self.tree_frame.pack(side=TOP, padx=10, pady=20)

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
        self.my_tree.column("Mote", anchor=W, stretch=False, width=100)
        self.my_tree.column("Puntuacion", anchor=CENTER, stretch=False, width=100)
        self.my_tree.column("Club", anchor=W, stretch=False, width=125)

        self.my_tree.heading("#0", text="", anchor=W)
        self.my_tree.heading("ID", text="ID", anchor=CENTER)
        self.my_tree.heading("Nombre", text="Nombre", anchor=W)
        self.my_tree.heading("Apellido", text="Apellido", anchor=W)
        self.my_tree.heading("SegApellido", text="SegApellido", anchor=W)
        self.my_tree.heading("Mote", text="Mote", anchor=W)
        self.my_tree.heading("Puntuacion", text="Puntuacion", anchor=W)
        self.my_tree.heading("Club", text="Club", anchor=W)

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
