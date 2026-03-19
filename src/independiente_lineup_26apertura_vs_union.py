import pandas as pd
import plotly.graph_objects as go
import sys
import os
from PIL import Image

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from Data.union_data import load_match_data
from union_vs_formacion import get_positions, get_substitutions
from Data.plantilla_completa import get_player_info

# =========================
# LOAD DATA
# =========================

df = load_match_data()
positions = get_positions()
subs = get_substitutions()
player_info = get_player_info()

df["#"] = df["Player"].map(lambda p: player_info.get(p, {}).get("number"))
df["Age"] = df["Player"].map(lambda p: player_info.get(p, {}).get("age"))
df["face"] = df["Player"].map(lambda p: player_info.get(p, {}).get("face"))
df["is_sub"] = df["Player"].isin(subs.keys())

# =========================
# MAP PLAYER POSITIONS
# =========================

df["x"] = df["Player"].map(lambda p: positions.get(p, (None, None))[0])
df["y"] = df["Player"].map(lambda p: positions.get(p, (None, None))[1])

offset = 3

# ajustar posiciones cuando hay sustitución
for sub, starter in subs.items():

    if starter in positions:

        center_x, center_y = positions[starter]

        # titular izquierda
        df.loc[df["Player"] == starter, "x"] = center_x - offset
        df.loc[df["Player"] == starter, "y"] = center_y

        # suplente derecha
        df.loc[df["Player"] == sub, "x"] = center_x + offset
        df.loc[df["Player"] == sub, "y"] = center_y

# =========================
# CREATE FIGURE
# =========================

fig = go.Figure()

# =========================
# LOAD IMAGES
# =========================

base_path = os.path.dirname(os.path.dirname(__file__))

cambio_path = os.path.join(base_path, "Assets", "cambio.png")
pitch_path = os.path.join(base_path, "Assets", "cancha1.png")
faces_path = os.path.join(base_path, "Assets", "faces")

cambio_img = Image.open(cambio_path)
pitch_img = Image.open(pitch_path)

# =========================
# ADD PITCH
# =========================

fig.add_layout_image(
    dict(
        source=pitch_img,
        xref="x",
        yref="y",

        x=0,
        y=100,

        sizex=100,
        sizey=100,

        sizing="stretch",

        layer="below"
    )
)

# =========================
# ADD PLAYERS (FOTO + NUMERO)
# =========================

df["#"] = df["#"].astype(str)

for _, row in df.iterrows():

    face_name = row["face"]

    if isinstance(face_name, str):

        face_file = os.path.join(faces_path, face_name)

        if os.path.exists(face_file):

            face_img = Image.open(face_file)

            # FOTO
            fig.add_layout_image(
                dict(
                    source=face_img,
                    xref="x",
                    yref="y",
                    x=row["x"],
                    y=row["y"],
                    sizex=10,
                    sizey=10,
                    xanchor="center",
                    yanchor="middle",
                    layer="above"
                )
            )

            # NUMERO
            fig.add_trace(
                go.Scatter(
                    x=[row["x"]],
                    y=[row["y"] - 6.5],
                    mode="markers+text",
                    text=[row["#"]],
                    textposition="middle center",
                    marker=dict(
                        size=30,
                        color="red",
                        symbol="square"
                    ),
                    textfont=dict(
                        color="white",
                        size=12,
                        family="Arial Black"
                    ),
                    customdata=[[
                        row["Player"], row["Gls"], row["Ast"], row["Sh"],
                        row["SoT"], row["Crs"], row["TklW"], row["Int"]
                    ]],
                    hovertemplate=
                    "<b>%{customdata[0]}</b><br>" +
                    "Goals: %{customdata[1]}<br>" +
                    "Assists: %{customdata[2]}<br>" +
                    "Shots: %{customdata[3]}<br>" +
                    "Shots on Target: %{customdata[4]}<br>" +
                    "Crosses: %{customdata[5]}<br>" +
                    "Tackles Won: %{customdata[6]}<br>" +
                    "Interceptions: %{customdata[7]}<br>" +
                    "<extra></extra>",
                    showlegend=False
                )
            )
# =========================
# ADD NAME
# =========================
name_y = []

for _, row in df.iterrows():

    if row["is_sub"]:
        name_y.append(row["y"] - 10)  # suplente abajo
    else:
        name_y.append(row["y"] + 6)   # titular arriba

fig.add_trace(
    go.Scatter(
        x=df["x"],
        y=name_y,
        mode="text",
        text=df["Player"],
        textfont=dict(color="white", size=15),
        hoverinfo="skip",
        showlegend=False
    )
)

# =========================
# ADD SUBSTITUTIONS ICON
# =========================

for sub, starter in subs.items():

    if starter in positions:

        center_x, center_y = positions[starter]

        fig.add_layout_image(
            dict(
                source=cambio_img,
                xref="x",
                yref="y",

                x=center_x,
                y=center_y,

                sizex=5,
                sizey=5,

                xanchor="center",
                yanchor="middle",

                layer="above"
            )
        )

# =========================
# AXES
# =========================

fig.update_xaxes(
    range=[0,100],
    visible=False,
    fixedrange=True,
    showgrid=False,
    zeroline=False
)

fig.update_yaxes(
    range=[0,100],
    visible=False,
    fixedrange=True,
    showgrid=False,
    zeroline=False
)
# =========================
# LAYOUT
# =========================

fig.update_layout(

    title="Independiente vs Unión Fecha 10 10/3/26",

    width=1400,
    height=1000,

    plot_bgcolor="black",
    paper_bgcolor="black",

    font=dict(color="white"),

    margin=dict(l=0, r=0, t=60, b=0),

    showlegend=False
)
# =========================
# SHOW
# =========================

fig.show()
fig.write_html("independiente_union_match_dashboard.html")