import sqlite3
from sqlite3 import Error as sqlerr

con = sqlite3.connect("tttournament.db")  #   add this row
cursor = con.cursor()

grupo_id = 1
ganador_perdedor = [
    (5, "Julian", "Levin", "Odi", 2, 1000, 0, 0, 0, 0, 0, 0),
    (3, "Ivan", "Caballero", "", 2, 1200, 0, 0, 0, 0, 0, 0),
    33,
    21,
]
resultads = [3, 0, 33, 21]


def partidoGrupo(grupo_id, ganador_y_perdedor, resultados, con, cur):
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
            print(values)

    except sqlerr as er:
        print(er)
        print(er.sqlite_errorcode)  # Prints 275
        print(er.sqlite_errorname)  # Prints SQLITE_CONSTRAINT_CHECK


#
partidoGrupo(1, ganador_perdedor, resultads, con, cursor)
