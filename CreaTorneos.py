#!/usr/bin/env python3.12
# -*- coding: utf-8 -*-

from tkinter import *
from tkinter import ttk, filedialog
from tkcalendar import Calendar, DateEntry # type: ignore
import time
import pathlib
from openpyxl import Workbook,load_workbook
import sys, os
from os import path 






def only_numbers(char):
 return char.replace(".", "0", 1).isdigit()



def hide(widget):
    # This will remove the widget from toplevel
    widget.pack_forget()


# Method to make Button(widget) visible
def show(widget, side, fill, padx, pady,expand=False):
    # This will recover the widget from toplevel
    widget.pack(side=side, fill=fill, 
                         padx=padx, pady=pady, expand=expand)


class Aplicacion():
    def __init__(self):

        self.raiz = Tk()
        self.raiz.title("Crea Torneos CTM Costa Azahar")
        
        self.wb = None
        # self.raiz.resizable(width=True, height=True)
        # self.raiz.geometry("800x600")

        
        # Declara variables de control
                                   
        self.num_jug = IntVar(value=1)
        self.num_grup = IntVar(value=1)
        self.num_grup_jugadores = IntVar(value=1)
        self.tipo_torneo = StringVar(value='Interno')
        self.nivel_torneo = StringVar(value='Intermedio')
        self.mensajes = StringVar(value='')
        self.sembrado   = StringVar(value='s')
        self.directory = StringVar(value='')
        self.directory.set(pathlib.Path().resolve())
        self.fecha_torneo = None

        
        self.lplayers = []
        self.lentries = []
        
        # Carga imagen para asociar a widget Label()
        # bundle_dir = path.abspath(path.dirname(file))
        # path_to_dat = path.join(bundle_dir, 'other-file.dat')  
        bundle_dir = getattr(sys, '_MEIPASS', path.abspath(os.path.dirname(__file__)))
        path_to_img = os.path.abspath(os.path.join(bundle_dir, 'costaazahar.png'))    
        self.ctmimagen = PhotoImage(file=path_to_img)
        self.raiz.iconphoto(False, self.ctmimagen)
        self.config()
        self.raiz.mainloop()

    def changeDir(self):
        dir = filedialog.askdirectory()
        self.directory.set(dir)

    def config(self):
        for i in self.raiz.winfo_children():
            i.destroy()

        self.validation = self.raiz.register(only_numbers)
        now = time.localtime()
        # Declara widgets de la ventana
        # En los widgets de tipo Spinbox, Checkbutton y Radiobutton
        # se utiliza la opción 'command' para llamar a la función 
        # 'calcular' para validar datos y calcular importe a 
        # pagar de forma inmediata

        self.row1 = ttk.Frame(self.raiz)
        self.row2 = ttk.Frame(self.raiz)
        self.row3 = ttk.Frame(self.raiz)
        self.row4 = ttk.Frame(self.raiz)
        self.cell1 = ttk.Frame(self.row1)
        self.cell2 = ttk.Frame(self.row2)
        self.cell3 = ttk.Frame(self.row2)
        self.cell4 = ttk.Frame(self.row3)
        self.cell5 = ttk.Frame(self.row3)
        self.cell6 = ttk.Frame(self.row4)
        self.cell7 = ttk.Frame(self.row4)

        # Add Calendar
        self.etiq_fecha_torneo = ttk.Label(self.cell4 , text="Fecha Torneo:")      
        self.calendario_torneo = DateEntry(self.cell4, selectmode = 'day',
               year = now.tm_year, month = now.tm_mon,
               day = now.tm_mday)
        
        
        
        self.logo_ctm = ttk.Label(self.raiz , image=self.ctmimagen, 
                                anchor="center") 
        
        self.etiq_num_jug = ttk.Label(self.cell1 , text="Numero Total Jugadores:")        
        self.entry_num_jug = ttk.Entry(self.cell1 ,textvariable=self.num_jug,  validate="key", validatecommand=(self.validation, '%S'))  
        # self.etiq_num_grupos = ttk.Label(self.cell2 , text="Numero Total Grupos:")                              
        # self.spin_num_grupos = ttk.Entry(self.cell2 ,textvariable=self.num_grup,  validate="key", validatecommand=(self.validation, '%S'))
        self.etiq_num_grupos = ttk.Label(self.cell2, text="Numero Total Grupos:")                               
        self.spin_num_grupos = Spinbox(self.cell2, from_=2, to=20, wrap=True,
                             textvariable=self.num_grup, 
                             state='readonly')
        self.etiq_num_jug_grp = ttk.Label(self.cell3, text="Numero Jugadores x Grupo:")                               
        self.spin_num_gruposj = Spinbox(self.cell3, from_=3, to=5, wrap=True,
                             textvariable=self.num_grup_jugadores, 
                             state='readonly') 
        self.etiq_tipo_torneo = ttk.Label(self.cell6 , text="Tipo Torneo:")
        self.radio_tipo_1 = ttk.Radiobutton(self.cell6 , text='Interno', 
                                      variable=self.tipo_torneo, value='Interno',
                                      command=None)
        self.radio_tipo_2 = ttk.Radiobutton(self.cell6 , text='Abierto', 
                                      variable=self.tipo_torneo, value='Abierto',
                                      command=None)
        self.radio_tipo_3 = ttk.Radiobutton(self.cell6 , text='Oficial', 
                                      variable=self.tipo_torneo, value='Oficial',
                                      command=None)
    
        self.etiq_nivel_torneo = ttk.Label(self.cell7 , text="Nivel del Torneo:")
        self.radio_nivel_1 = ttk.Radiobutton(self.cell7 , text='Principiante', 
                                      variable=self.nivel_torneo, value='Principiante',
                                      command=None)
        self.radio_nivel_2 = ttk.Radiobutton(self.cell7 , text='Intermedio', 
                                      variable=self.nivel_torneo, value='Intermedio',
                                      command=None)
        self.radio_nivel_3 = ttk.Radiobutton(self.cell7 , text='Avanzado', 
                                      variable=self.nivel_torneo, value='Avanzado',
                                      command=None)
        self.radio_nivel_3 = ttk.Radiobutton(self.cell7 , text='Mixto', 
                                      variable=self.nivel_torneo, value='Mixto',
                                      command=None)
        
        self.etiq_dir = ttk.Label(self.raiz , text="Se guardara en la carpeta:")
        self.dir_label = ttk.Label(self.raiz, textvariable=self.directory,
                foreground="black", background="white",
                    borderwidth=5, anchor="e")

     
        self.rowButtons= ttk.Frame(self.raiz)
                                
        self.boton_reset = ttk.Button(self.rowButtons , text="Reset", 
                                 command = self.reset)    
        self.change_dir = ttk.Button(self.rowButtons , text="Cambiar Carpeta", 
                                 command = self.changeDir)                     
        self.boton_add_players = ttk.Button(self.rowButtons , text="Add Cab Series", 
                                 command = self.addPlayers) 
        self.rowPlayers= ttk.Frame(self.raiz)

        self.boton_salir = ttk.Button(self.raiz , text="Salir", 
                                 command=sys.exit)       


        self.logo_ctm.pack( side=TOP,
                          padx=10, pady=5)
        
        self.row3.pack(side=TOP,fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.row1.pack(side=TOP,fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.row2.pack(side=TOP,fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.row4.pack(side=TOP,fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.etiq_num_jug.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=10, pady=5)
        self.entry_num_jug.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=20, pady=5)
        self.etiq_num_grupos.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=10, pady=5)
        self.spin_num_grupos.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=20, pady=5) 
        self.etiq_num_jug_grp.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=10, pady=5)
        self.spin_num_gruposj.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=20, pady=5) 
        self.etiq_fecha_torneo.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=10, pady=5)
        self.calendario_torneo.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=20, pady=5) 

        self.cell1.pack(side=LEFT, fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.cell2.pack(side=LEFT, fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.cell3.pack(side=LEFT, fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.cell4.pack(side=LEFT, fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.cell5.pack(side=LEFT, fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.cell6.pack(side=LEFT, fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        self.cell7.pack(side=LEFT, fill=BOTH, expand=TRUE, 
                          padx=10, pady=5)
        # viaje = Spinbox(self, from_=1, to=20, wrap=TRUE,
        #                      textvariable=num_jug, 
        #                      state='readonly',
        #                      command=None)                    
        # 

                                 
                                                     
        
     
        self.etiq_tipo_torneo.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=10, pady=5,anchor=CENTER)
        self.radio_tipo_1.pack(side=TOP, fill=BOTH, expand=TRUE, 
                         padx=20, pady=5)
        self.radio_tipo_2.pack(side=TOP, fill=BOTH, expand=TRUE, 
                    padx=20, pady=5)
        self.radio_tipo_3.pack(side=TOP, fill=BOTH, expand=TRUE, 
                         padx=20, pady=5)
        self.etiq_nivel_torneo.pack(side=TOP, fill=BOTH, expand=TRUE, 
                        padx=10, pady=5,anchor=CENTER)
        self.radio_nivel_1.pack(side=TOP, fill=BOTH, expand=TRUE, 
                         padx=20, pady=5)
        self.radio_nivel_2.pack(side=TOP, fill=BOTH, expand=TRUE, 
                    padx=20, pady=5)
        self.radio_nivel_3.pack(side=TOP, fill=BOTH, expand=TRUE, 
                         padx=20, pady=5)
        self.etiq_dir.pack(side=TOP, fill=BOTH, expand=TRUE, 
                         padx=20, pady=5)
        self.dir_label.pack(side=TOP, fill=BOTH, expand=TRUE, 
                         padx=20, pady=5)
        self.rowButtons.pack(side=TOP, fill=Y,  
                         padx=10, pady=10)
        
        self.change_dir.pack(side=LEFT, fill=Y, 
                         padx=10, pady=10)   
        self.boton_add_players.pack(side=LEFT, fill=Y, 
                         padx=10, pady=10)    
        self.boton_salir.pack(side=BOTTOM, fill=Y, 
                         padx=10, pady=10)  

    def additionalField(self, i, row):
        player_label = ttk.Label(row, text= "Cab Serie {number}".format(number=i))
        player_entry = ttk.Entry(row)
        self.lentries.append(player_entry)
        player_label.pack(side=LEFT, 
                        padx=5, pady=5)       
        player_entry.pack(side=LEFT, 
                        padx=5, pady=5) 
        
    def crear_excel(self):
        loop_err = False
        for player in self.lentries:
            if player.get() == '' or player.get() == None :
                loop_err = True
            else:
                self.lplayers.append(player.get())
        if not loop_err:
            self.torneo()
        else:
            self.mensajeador = ttk.Label(self.raiz, textvariable=self.mensajes, 
            foreground="yellow", background="black",
                borderwidth=5, anchor="e")
            self.mensajeador.pack(side=BOTTOM, fill=BOTH, expand=True, 
                    padx=20, pady=5)      
            self.mensajes.set("¡Almenos una de las casillas esta vacia!")
            self.raiz.after(3000, self.mensajeador.destroy)
    
    def errMensajes(self,mensaje, tiempo=3000):
        self.mensajeador = ttk.Label(self.raiz, textvariable=self.mensajes,
            foreground="yellow", background="black",
                borderwidth=5, anchor="e")
        self.mensajeador.pack(side=BOTTOM, fill=BOTH, expand=True, 
                padx=20, pady=5)      
        self.mensajes.set(mensaje)
        self.raiz.after(tiempo, self.mensajeador.destroy)

    def addPlayers(self):
        num_jug = int(self.num_jug.get())
        num_grup = int(self.num_grup.get())
        num_grup_jugadores = int(self.num_grup_jugadores.get())
        self.fecha_torneo = self.calendario_torneo.get_date()
        if (num_jug < 6):
            self.errMensajes("¡Tiene que haber al menos 6 jugadores!")
        elif((num_grup_jugadores * num_grup - (num_grup_jugadores - 1)) > num_jug):
            self.errMensajes("¡Demasiados grupos para tan pocos jugadores, para estos grupos {grup} con minimo de {min} necesitas almenos {total}. Baja cantidad de grupos!".format(grup=num_grup,min= num_grup_jugadores, total=(num_grup_jugadores * num_grup - (num_grup_jugadores - 1))), 7000)
        elif((num_grup_jugadores * num_grup) < num_jug):
            self.errMensajes("¡No puede haber mas jugadores {jug} que el maximo de jugadores {total}!".format(jug=num_jug,total= num_grup_jugadores * num_grup))


        else :
            for i in self.raiz.winfo_children():
                i.destroy()

            self.logo_ctm = ttk.Label(self.raiz , image=self.ctmimagen, 
                                anchor="center") 

            self.rowPlayers= ttk.Frame(self.raiz)
            self.rowButtons= ttk.Frame(self.raiz)                           
            self.boton_reset = ttk.Button(self.rowButtons , text="Reset", 
                                    command = self.reset)
            self.boton_crear_excel = ttk.Button(self.rowButtons , text="Crear Excel", 
                                    command = self.crear_excel)   
            self.boton_salir = ttk.Button(self.raiz , text="Salir", 
                                    command=sys.exit)     
            self.logo_ctm.pack( side=TOP,
                        padx=10, pady=5)
            
            self.rowPlayers.pack(side=TOP, fill=BOTH, expand=TRUE,
                            padx=10, pady=10)  
            self.rowButtons.pack(side=TOP, fill=Y,  
                            padx=10, pady=10)
            self.boton_reset.pack(side=LEFT, fill=Y, 
                            padx=10, pady=10)
            self.boton_crear_excel.pack(side=LEFT, fill=Y, 
                            padx=10, pady=10)   
            self.boton_salir.pack(side=BOTTOM, fill=Y, 
                            padx=10, pady=10)  
            

            row = None

            for n in range(1, num_jug+1):
                if n%4 == 1:
                    row = ttk.Frame(self.rowPlayers)
                    row.pack(side=TOP, fill=Y, 
                            padx=10, pady=10)  
                self.additionalField(n, row)  

    def reset(self):
        for i in self.raiz.winfo_children():
            i.destroy()
        self.lplayers.clear()
        self.lentries.clear()
        self.config()
    
    def final(self):
        for i in self.raiz.winfo_children():
            i.destroy()
        self.mensajeador = ttk.Label(self.raiz, textvariable=self.mensajes,
            foreground="yellow", background="black",
                borderwidth=5, anchor="e")
        self.boton_salir = ttk.Button(self.raiz , text="Salir", 
                                 command=sys.exit)    
        self.mensajeador.pack(side=BOTTOM, fill=BOTH, expand=True, 
                padx=20, pady=5)      
        self.boton_salir.pack(side=BOTTOM, fill=Y, 
                         padx=10, pady=10)  
        self.mensajes.set("¡Torneo Creado!")

    def addToCell(self,sheet, cell, text):

        ws = self.wb[sheet]
        ws[cell] = text

    def torneo(self):
        tipo_torneo = 'B1'
        fecha = 'B2'
        categoria = 'B3'
        inscritos_total = 'B4'
        inscritos = list(range(7, 46))
        def fillHoja():
            ws = self.wb['Hoja1']
            ws[tipo_torneo] = self.tipo_torneo.get()
            ws[fecha] = self.fecha_torneo
            ws[categoria] = self.nivel_torneo.get()
            print(self.lplayers)
            print(len(self.lplayers))
            ws[inscritos_total] = len(self.lplayers)
            for player_pos in range(len(self.lplayers)):
                cell = 'B{num}'.format(num=inscritos[player_pos])
                ws[cell] = self.lplayers[player_pos]

        bundle_dir = getattr(sys, '_MEIPASS', path.abspath(os.path.dirname(__file__)))

        if (self.num_grup_jugadores.get() == 3):
            path_to_xls = os.path.abspath(os.path.join(bundle_dir, 'Planillas para Torneo Interno G3.xlsx'))    
            self.wb = load_workbook(path_to_xls)
            self.wb.template = True
            fillHoja()
            self.torneo3()
        elif (self.num_grup_jugadores.get() == 4):
            path_to_xls = os.path.abspath(os.path.join(bundle_dir, 'Planillas para Torneo Interno G4.xlsx'))    
            self.wb = load_workbook(path_to_xls)
            self.wb.template = True
            fillHoja()
            self.torneo4()
        elif (self.num_grup_jugadores.get() == 5):
            path_to_xls = os.path.abspath(os.path.join(bundle_dir, 'Planillas para Torneo Interno G5.xlsx'))    
            self.wb = load_workbook(path_to_xls)
            self.wb.template = True
            fillHoja()
            self.torneo5()
        else:
            pass

    def torneo3(self):
        ws = self.wb['SORTEO']
        SORTEO = {
        1: ("C5","B5","B6","B7","B8"),
        2: ("G5","F5","F6","F7","F8"),
        3: ("K5","J5","J6","J7","J8"),
        4: ("O5","N5","N6","N7","N8"),
        5: ("S5","R5","R6","R7","R8"),
        6: ("C11","B11","B12","B13","B14"),
        7: ("G11","F11","F12","F13","F14"),
        8: ("K11","J11","J12","J13","J14"),
        9: ("O11","N11","N12","N13","N14"),
        10: ("S11","R11","R12","R13","R14"),
        11: ("C17","B17","B18","B19","B20"),
        12: ("G17","F17","F18","F19","F20"),
        13: ("K17","J17","J18","J19","J20"),
        14: ("O17","N17","N18","N19","N20"),
        15: ("S17","R17","R18","R19","R20"),
        16: ("C23","B23","B24","B25","B26"),
        17: ("G23","F23","F24","F25","F26"),
        18: ("K23","J23","J24","J25","J26"),    
        19: ("O23","N23","N24","N25","N26"),
        20: ("S23","R23","R24","R25","R26"),
        }
        self.creaTorneos(ws,SORTEO)


        
    def torneo4(self):
        ws = self.wb['SORTEO']
        SORTEO = {
        1: ("C5","B5","B6","B7","B8","B9"),
        2: ("G5","F5","F6","F7","F8","F9"),
        3: ("L5","K5","K6","K7","K8","K9"),
        4: ("Q5","P5","P6","P7","P8","P9"),
        5: ("C11","B11","B12","B13","B14","B15"),
        6: ("G11","F11","F12","F13","F14","F15"),
        7: ("L11","K11","K12","K13","K14","K15"),
        8: ("Q11","P11","P12","P13","P14","P15"),
        10: ("C17","B17","B18","B19","B20","B21"),
        11: ("G17","F17","F18","F19","F20","F21"),
        12: ("L17","K17","K18","K19","K20","K21"),
        13: ("Q17","P17","P18","P19","P20","P21"),
        }
        self.creaTorneos(ws,SORTEO)
    
    def torneo5(self):
        ws = self.wb['SORTEO']
        SORTEO = {
        1: ("C5","B5","B6","B7","B8","B9","B10"),
        2: ("G5","F5","F6","F7","F8","F9", "F10"),
        3: ("K5","J5","J6","J7","J8","J9", "J10"),
        4: ("O5","N5","N6","N7","N8","N9", "N10"),
        5: ("C12","B12","B13","B14","B15","B16","B17"),
        6: ("G12","F12","F13","F14","F15","F16", "F17"),
        7: ("K12","J12","J13","J14","J15","J16", "J17"),
        8: ("O12","N12","N13","N14","N15","N16", "N17"),
        9: ("C19","B19","B20","B21","B22","B23","B24"),
        10: ("G19","F19","F20","F21","F22","F23", "F24"),
        }
        self.creaTorneos(ws,SORTEO)

    def creaTorneos(self, ws, SORTEO):
        row = 0
        player = 0
        reverse = 0
        position = 2
        for num_grp in range(1, int(self.num_grup_jugadores.get()) + 1):
            for grp in range(1, int(self.num_grup.get()) + 1):
                ws[SORTEO[grp][0]] = "Mesa {num}".format(num = grp)
                if len(self.lplayers) <= player:
                    break
                else:
                    if row % 2 == 0:
                        self.addToCell("SORTEO", SORTEO[grp][position], self.lplayers[player])
                    else:   
                        self.addToCell("SORTEO", SORTEO[self.num_grup.get() - reverse][position], self.lplayers[player])
                        reverse = reverse + 1
                player = player + 1
            row = row + 1
            position = position + 1
            reverse = 0
        self.wb.save(os.path.join(self.directory.get(), 'Torneo_{grps}_{jugxgrp}_{tipo}_{nivel}_{fecha}.xls'.format(grps=self.num_grup.get(), jugxgrp=self.num_grup_jugadores.get(),tipo=self.tipo_torneo.get(),nivel=self.nivel_torneo.get(),fecha=self.fecha_torneo)))
        self.final()

        

def main():
    mi_app = Aplicacion()
    return 0

if __name__ == '__main__':
    main()