from sqlite3 import Error as sqlerr
from tkinter import (
    BOTTOM,
    CENTER,
    LEFT,
    NO,
    RIGHT,
    TOP,
    TRUE,
    Button,
    Frame,
    Label,
    S,
    Scrollbar,
    W,
    X,
    Y,
    messagebox,
    ttk,
)

from MainFrame import MainFrame
from Torneo import Torneo
from TorneoAdd import TorneoAdd

global count
count = 0
global count2
count2 = 0


def only_numbers(char):
    return char.replace(".", "0", 1).isdigit()


class LigaMenu(MainFrame):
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
            text="Lista Torneos",
            command=lambda: TorneoList(self.master, LigaMenu),
        )
        self.etiq_jugadores = Label(self.row1, text="Ver Lista de Torneos")
        self.boton_add = Button(
            self.row2,
            text="Añadir",
            command=lambda: TorneoAdd(self.master, LigaMenu),
        )
        self.etiq_add = Label(self.row2, text="Añadir un jugador torneo")

        self.row1.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row2.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row3.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.row4.pack(side=TOP, fill=Y, anchor=W, padx=10, pady=5)
        self.boton_torneos.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_jugadores.pack(side=LEFT, expand=TRUE, padx=20, pady=5)
        self.boton_add.pack(side=LEFT, expand=TRUE, padx=10, pady=5)
        self.etiq_add.pack(side=LEFT, expand=TRUE, padx=20, pady=5)

        self.boton_atras.pack(side=RIGHT, fill=Y, padx=10, pady=10)


class TorneoList(MainFrame):
    def __init__(self, container, previous_page=None):
        super().__init__(container, previous_page)
        self.destroyFrame()
        self.defineBasics()
        try:
            self.master.cur.execute(
                """SELECT rowid, fecha,tipo_torneo,nivel_torneo,num_jug,estatus  
                FROM torneo order by fecha DESC"""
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
        self.my_tree.configure(selectmode="browse")
        self.my_tree.pack()
        self.tree_scroll_Y.config(command=self.my_tree.yview)
        self.tree_scroll_X.config(command=self.my_tree.xview)
        self.my_tree["columns"] = (
            "ID",
            "Fecha",
            "Tipo",
            "Nivel",
            "Inscritos",
            "Estatus",
        )
        self.my_tree.column("#0", width=0, stretch=NO)
        self.my_tree.column("ID", anchor=CENTER, stretch=False, width=25)
        self.my_tree.column("Fecha", anchor=W, stretch=False, width=75)
        self.my_tree.column("Tipo", anchor=W, stretch=False, width=75)
        self.my_tree.column("Nivel", anchor=W, stretch=False, width=75)
        self.my_tree.column("Inscritos", anchor=W, stretch=False, width=75)
        self.my_tree.column("Estatus", anchor=CENTER, stretch=False, width=50)

        self.my_tree.heading("#0", text="", anchor=W)
        self.my_tree.heading("ID", text="ID", anchor=CENTER)
        self.my_tree.heading("Fecha", text="Fecha", anchor=W)
        self.my_tree.heading("Tipo", text="Tipo", anchor=W)
        self.my_tree.heading("Nivel", text="Nivel", anchor=W)
        self.my_tree.heading("Inscritos", text="Inscritos", anchor=W)
        self.my_tree.heading("Estatus", text="Estatus", anchor=W)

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
                    ),
                    tags=("oddrow",),
                )

            count += 1

        self.add_frame = Frame(self.master)
        self.add_frame.pack(side=RIGHT, pady=10)
        self.column_actions.pack(side=RIGHT, padx=10, pady=10)
        self.row_actions1.pack(side=LEFT, fill=X, padx=10, pady=10, anchor="w")

        self.update_button = Button(
            self.row_actions1, text="Cargar torneo", command=self.load
        )
        self.update_button.pack(side=LEFT, fill=Y, padx=10, pady=10)
        self.boton_atras.pack(side=LEFT, fill=Y, padx=10, pady=10)

    def load(self):
        selected = self.my_tree.focus()
        self.values_selected = self.my_tree.item(selected, "values")
        Torneo(self.master, self.values_selected[0], TorneoList)
