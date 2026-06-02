import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import sqlite3

st.title("Formulario en Streamlit")

st.sidebar.markdown("# Captura de ventas")

imagenes_usuarios = {
    "Jose": "Jose.png",
    "Rodigro": "Rodrigo.png",
    "Valentina": "Valentina.png",
    "Noel": "Noel.png",
    "Mateo": "Mateo.jpg"
}

def conexionBD():
    conn = sqlite3.connect("bdVentas.db")
    return conn

def crear_tabla():
    conn = conexionBD()
    cursor = conn.cursor()
    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL,
            producto TEXT NOT NULL,
            cantidad INTEGER,
            p_unit REAL,
            subtotal REAL,
            total REAL
        )
        '''
    )
    conn.commit()
    conn.close()

def lee_ventas():
    conn = conexionBD()
    df = pd.read_sql_query("SELECT * FROM ventas", conn)
    conn.close()
    return df

def guarda_ventas(lista_datos):
    conn = conexionBD()
    with conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO ventas (usuario, producto, cantidad, p_unit, subtotal, total) VALUES (?,?,?,?,?,?)', lista_datos)
        conn.commit()


crear_tabla()
#st.dataframe(lee_ventas())
with st.container(border=True):
    header = st.columns([1, 2, 1])

    header[0].image("OnePiece.png") 

    usuario = header[1].selectbox(
        "Selecciona al usuario:",
        ["Jose", "Rodigro", "Valentina", "Noel", "Mateo"],
        help="Selecciona un usuario",
        placeholder="Usuario",
        index=None
    )

    if usuario is not None and usuario in imagenes_usuarios:
        header[2].image(imagenes_usuarios[usuario], caption=usuario)
    else:
        header[2].image("OnePiece.png")

    with st.container(border=False):
        producto = header[1].selectbox(
            "Selecciona el producto:",
            ["Refresco", "Sabritas", "Yogurt", "Galletas", "Leche"],
            help="Selecciona un producto",
            placeholder="Producto",
            index=None
        )

        cantidad = header[1].slider("Cantidad:", 0, 20, 0, 1)

        precios = {
            "Refresco": 21,
            "Sabritas": 18,
            "Yogurt": 38,
            "Galletas": 17,
            "Leche": 45
        }

        Precio_unitario = precios.get(producto, 0)
        subtotal = Precio_unitario * cantidad
        total = subtotal * (1 + 0.16)

        header[1].write(f"Precio unitario: ${Precio_unitario}")
        header[1].write(f"Subtotal: ${subtotal}")
        header[1].write(f"Total (IVA): ${total:.2f}")

    with st.form("Boton", border=False):
        enviar = st.form_submit_button("Realizar")

        if enviar:
            if producto is None or usuario is None or cantidad == 0:
                st.warning("Por favor selecciona un usuario, un producto y una cantidad mayor a 0.")
            else:
                guarda_ventas([usuario, producto, cantidad, Precio_unitario, subtotal, total])

                st.success("¡Compra realizada!")

    st.dataframe(lee_ventas())

#st.subheader("Historial de ventas")
#st.dataframe(st.session_state.historial_df)