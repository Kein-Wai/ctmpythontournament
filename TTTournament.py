import os
import sqlite3
import sys
from os import path
from tkinter import PhotoImage, Tk

from MainMenu import MainMenu


class Aplicacion(Tk):
    def __init__(self):
        super().__init__()
        self.title("Crea Torneos CTM Costa Azahar")
        self.geometry("1000x700")
        self.con = sqlite3.connect("tttournament.db")
        self.cur = self.con.cursor()
        setDB(self.con, self.cur)
        self.breadcrumbs = []
        bundle_dir = getattr(sys, "_MEIPASS", path.abspath(os.path.dirname(__file__)))
        self.path_to_img = os.path.abspath(os.path.join(bundle_dir, "costaazahar.png"))
        self.ctmimagen = PhotoImage(file=self.path_to_img)
        self.iconphoto(False, self.ctmimagen)

        MainMenu(self)
        self.mainloop()

    def destroyFrame(self):
        for i in self.raiz.winfo_children():
            i.destroy()


def AddPlayer():
    pass


def EditPlayer():
    pass


def DeletePlayer():
    pass


def ListPlayer():
    pass


def AddClub():
    pass


def EditClub():
    pass


def ListClub():
    pass


def DeleteClub():
    pass


def setDB(con, cur):
    cur.execute(
        """CREATE TABLE IF NOT EXISTS player (
            nombre VARCHAR(64) NOT NULL,
            apellido VARCHAR(64) NOT NULL, 
            segapellido VARCHAR(64),
            mote VARCHAR(64),
            club_id INTEGER, 
            puntuacion INTEGER,
            part_ganados INTEGER DEFAULT 0,
            part_perdidos INTEGER DEFAULT 0,
            set_ganados INTEGER DEFAULT 0,
            set_perdidos INTEGER DEFAULT 0,
            torneos_ganados INTEGER DEFAULT 0,
            ligas_ganadas INTEGER DEFAULT 0,
            UNIQUE(nombre, apellido, segapellido, mote));"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS club (
                nombre VARCHAR(64) PRIMARY KEY UNIQUE,
                ciudad VARCHAR(64));"""
    )

    cur.execute(
        """CREATE TABLE IF NOT EXISTS torneo (
                fecha VARCHAR(64) NOT NULL,
                nombre VARCHAR(64) NOT NULL,
                num_jug INTEGER NOT NULL,
                num_grup INTEGER, 
                num_grup_jugadores INTEGER,
                tipo_torneo VARCHAR(16),
                nivel_torneo VARCHAR(16),
                ronda VARCHAR(16),
                estatus VARCHAR(16),
                tipo_eliminatoria VARCHAR(32),
                jug_eliminatoria INTEGER,
                sorteo_eliminatoria VARCHAR(32),
                todos_los_puestos VARCHAR(8),
                grupos_creados VARCHAR(8),
                eliminatorias_creadas VARCHAR(8)
                );"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS liga (
                fecha VARCHAR(64) NOT NULL,
                nombre VARCHAR(64) NOT NULL,
                num_jug INTEGER NOT NULL,
                tipo_torneo VARCHAR(16),
                nivel_torneo VARCHAR(16),
                estatus VARCHAR(16));"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS grupo (
                torneo_id INTEGER NOT NULL,
                grupo INTEGER NOT NULL,
                estatus VARCHAR(16));"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS eliminatoria (
                torneo_id INTEGER NOT NULL,
                ronda VARCHAR(32) NOT NULL,
                ronda_id INTEGER NOT NULL,
                estatus VARCHAR(16));"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS grupo_clas (
                grupo_id INTEGER NOT NULL,
                jug_id INTEGER NOT NULL,
                partidos_ganados INTEGER DEFAULT 0,
                partidos_perdidos INTEGER DEFAULT 0,
                set_ganados INTEGER DEFAULT 0,
                set_perdidos INTEGER DEFAULT 0,
                puntos_ganados INTEGER DEFAULT 0,
                puntos_perdidos INTEGER DEFAULT 0,
                puntos_clas INTEGER DEFAULT 0,
                posicion INTEGER);"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS liga_clas (
                liga_id INTEGER NOT NULL,
                jug_id INTEGER NOT NULL,
                partidos_ganados INTEGER,
                partidos_perdidos INTEGER,
                set_ganados INTEGER,
                set_perdidos INTEGER,
                puntos_ganados INTEGER,
                puntos_perdidos INTEGER,
                puntos_clas INTEGER,
                posicion INTEGER,
                estatus VARCHAR(16));"""
    )
    cur.execute(
        """CREATE TABLE IF NOT EXISTS partido (
                fecha VARCHAR(64) NOT NULL,
                torneo_id INTEGER,
                grupo_id INTEGER,
                eliminatoria_id INTEGER,
                liga_id INTEGER,
                jug_uno_id INTEGER NOT NULL,
                jug_dos_id INTEGER NOT NULL,
                set_uno_jug_uno INTEGER DEFAULT 0,
                set_uno_jug_dos INTEGER DEFAULT 0,
                set_dos_jug_uno INTEGER DEFAULT 0,
                set_dos_jug_dos INTEGER DEFAULT 0,
                set_tres_jug_uno INTEGER DEFAULT 0,
                set_tres_jug_dos INTEGER DEFAULT 0,
                set_cuatro_jug_uno INTEGER DEFAULT 0,
                set_cuatro_jug_dos INTEGER DEFAULT 0,
                set_cinco_jug_uno INTEGER DEFAULT 0,
                set_cinco_jug_dos INTEGER DEFAULT 0,
                set_seis_jug_uno INTEGER DEFAULT 0,
                set_seis_jug_dos INTEGER DEFAULT 0,
                set_siete_jug_uno INTEGER DEFAULT 0,
                set_siete_jug_dos INTEGER DEFAULT 0,
                set_ganados_jug_uno INTEGER DEFAULT 0,
                set_ganados_jug_dos INTEGER DEFAULT 0,
                ganador_id INTEGER,
                estatus VARCHAR(16));"""
    )


def main():
    Aplicacion()
    return 0


if __name__ == "__main__":
    main()
