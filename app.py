import streamlit as st
import pandas as pd
from database.conexion_db import ConexionDB
from repositories.alumno_repository import AlumnoRepository
from services.alumno_service import AlumnoService

st.set_page_config(
    layout="centered",
    page_title="Unidad 1"
    )

st.html(
    """
    <style>
    h1 {
        text-align: center !important;
    }
    p{
        font-size: 20px !important;
    }
    input{
        font-size: 20px !important;
    }
    div[class="react-aria-TextField"] div{
        min-height: 50px !important;
    }
    div[class="react-aria-ComboBox"] div{
        min-height: 50px !important;
    }
    div[data-testid="stTabs"] div{
        min-width: 75px !important;
    }
    div[data-testid="stButton"] button{
        min-height: 60px !important;
        min-width: 150px !important;
    }
    </style>
    """
)

st.title("Alumnos")

conexion = ConexionDB()
conn = conexion.crear_conexion()
repository = AlumnoRepository(conn)
service = AlumnoService(repository)

tab1, tab2 = st.tabs(["Registar", "Listar"])

with tab1:
    nombre = st.text_input("Nombre del Alumno") 
    materia = st.selectbox("Materia", options=["Computación en la Nube", "Aprendizaje de Maáquina"])
    nota = st.number_input("Nota", min_value=0, value=None)
    registrar = st.button("Registrar")

    if registrar:
        try:
            id = service.registrar(nombre, materia, nota)
            conn.commit()
            st.success(f"Alumno creado con el id {id}")

        except Exception as e:
            st.error(str(e))


with tab2:
    listar = st.button("Listar")

    if listar:
        alumnos = service.listar()
        df = pd.DataFrame(
            [
                {
                    "alumno_id":alumno.alumno_id,
                    "nombre":alumno.nombre,
                    "materia":alumno.materia,
                    "nota":alumno.nota
                }
                for alumno in alumnos
            ]
        )
        st.dataframe(df, hide_index=True)