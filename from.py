import streamlit as st

st.title("Formulario de registro estudiantil")

nombre = st.text_input("Nombre Completo")
edad = st.number_input("edad", min_value=0, max_value=80)
carrera = st.selectbox("Carrera", ["Ingeniera en computacion", "Diseño Web", "Tecnico en Informatica"])
comentario=st.text_area("comentario adicional (opcional)")

if st.button("Enviar"):
    st.write("### Datos ingresados:")
    st.write(f"**Nombre Completo:** {nombre}")
    st.write(f"**Edad:** {edad}")
    st.write(f"**Carrera selecciona:** {carrera}")
    st.write(f"**Comentario:** {comentario}")
    st.success(" Formulario enviado con éxito.")