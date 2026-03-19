import pandas as pd

def load_match_data():

    data = {
        "Player":[
            "Gabriel Ávalos","Matías Abaldo","Facundo Valdéz","Ignacio Malcorra",
            "Lautaro Millán","Luciano Cabral","Ignacio Pussetto","Santiago Montiel",
            "Iván Marcone","Fernández Cedrés","Facundo Zabala","Kevin Lomónaco",
            "Juan Fedorco","Leonardo Godoy","Santiago Arias","Rodrigo Rey"
        ],

        "Pos":[
            "FW","LW","FW","AM","AM","FW","RW","MF","DM","DF","LB","CB","CB","RB","DF","GK"
        ],

        "Min":[90,80,10,90,45,45,62,28,80,10,90,90,90,45,45,90],

        "Gls":[2,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0],

        "Ast":[1,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0],

        "Sh":[5,0,0,3,0,1,1,2,0,0,0,0,1,0,0,0],

        "SoT":[2,0,0,1,0,0,1,1,0,0,0,0,1,0,0,0],

        "Crs":[0,1,0,9,3,1,1,2,0,0,4,1,0,0,3,0],

        "TklW":[1,1,0,0,0,0,0,0,1,2,2,1,2,0,4,0],

        "Int":[0,1,0,0,0,0,0,0,0,0,1,1,1,1,1,0]
    }

    return pd.DataFrame(data)