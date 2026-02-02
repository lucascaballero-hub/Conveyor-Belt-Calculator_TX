import streamlit as st
import math

st.set_page_config(page_title="Cálculo de Bandas TX", layout="centered")

st.title("SISTEMA DE CÁLCULO TX")

# Menú lateral o pestañas
modo = st.radio("Seleccione el modo de cálculo:", ["Flujo volumétrico", "Altura máxima"])

st.divider()

# Inputs comunes
v = st.number_input("Velocidad cinta (v) [m/seg]", value=1.0, format="%.2f")
theta = st.number_input("Ángulo de reposo (θ) [°]", value=20.0)
beta = st.number_input("Ángulo de rodillo (β) [°]", value=30.0)
b = st.number_input("Ancho rodillo central (b) [m]", value=0.5, format="%.3f")
rho = st.number_input("Densidad (ρ) [Ton/m³]", value=1.5, format="%.2f")

tant = math.tan(math.radians(theta))
tanb = math.tan(math.radians(beta))

if modo == "Flujo volumétrico":
    h_total = st.number_input("Altura máxima (h) [m]", value=0.2, format="%.3f")
    if st.button("CALCULAR"):
        try:
            hb = (h_total - (b * tant / 4)) / (1 + (tant / (2 * tanb)))
            if hb < 0:
                st.error("h insuficiente para la geometría.")
            else:
                s = b + 2 * (hb / tanb)
                area = (b * hb + (hb**2) / tanb) + (tant * s**2) / 6
                dv_dt = area * v * 3600
                dm_dt = (dv_dt * rho) * 1000
                
                st.success(f"Flujo Volumétrico: {dv_dt:.2f} m³/h")
                st.info(f"Flujo Másico: {dm_dt:.2f} Kg/h")
                st.caption(f"Área Transversal: {area:.4f} m²")
        except Exception as e:
            st.error(f"Error: {e}")

else: # Modo Altura Máxima
    dv_dt = st.number_input("Flujo Volumétrico (dV/dt) [m³/h]", value=100.0)
    if st.button("CALCULAR"):
        try:
            area_transversal = (dv_dt / 3600) / v
            dm_dt = (dv_dt * rho) * 1000
            A = (1/tanb) + (2 * tant / (3 * tanb**2))
            B = b + (2 * b * tant / (3 * tanb))
            C = (tant * b**2 / 6) - area_transversal
            disc = B**2 - 4 * A * C
            if disc < 0:
                st.error("Área insuficiente.")
            else:
                hb = (-B + math.sqrt(disc)) / (2 * A)
                s = b + 2 * (hb / tanb)
                h_max = hb + (s / 4) * tant
                st.success(f"Altura Máxima (h): {h_max:.4f} m")
                st.info(f"Flujo Másico: {dm_dt:.2f} Kg/h")
        except Exception as e:
            st.error(f"Error: {e}")
