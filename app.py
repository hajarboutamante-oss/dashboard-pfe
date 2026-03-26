import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# TITRE
# ==============================
st.title("Dashboard PFE - Réseau Aéraulique")

# ==============================
# SIDEBAR (paramètres)
# ==============================
st.sidebar.header("Paramètres")

Q_ref = st.sidebar.slider("Débit de référence (m3/h)", 1000, 50000, 20000)
DP_ref = st.sidebar.slider("Perte de charge (Pa)", 100, 2000, 800)

p_lin = st.sidebar.number_input("Pertes linéaires (Pa)", value=500)
p_sing = st.sidebar.number_input("Pertes singulières (Pa)", value=300)

C1 = st.sidebar.number_input("C1 (Pa)", value=1036)
C2 = st.sidebar.number_input("C2 (Pa)", value=706)
C3 = st.sidebar.number_input("C3 (Pa)", value=1002)

# ==============================
# RESULTATS
# ==============================
st.header("Résultats")

st.write(f"Débit : {Q_ref} m3/h")
st.write(f"Perte de charge : {DP_ref} Pa")

# ==============================
# 1. COURBE ΔP = f(Q)
# ==============================
st.subheader("Courbe ΔP = f(Q)")

Q = np.linspace(1000, 50000, 50)
DP = DP_ref * (Q / Q_ref)**2

fig1, ax1 = plt.subplots()
ax1.plot(Q, DP)
ax1.set_xlabel("Débit (m3/h)")
ax1.set_ylabel("Perte de charge (Pa)")

st.pyplot(fig1)

# ==============================
# 2. CAMEMBERT
# ==============================
st.subheader("Répartition des pertes")

labels = ['Linéaires', 'Singulières']
values = [p_lin, p_sing]

fig2, ax2 = plt.subplots()
ax2.pie(values, labels=labels, autopct='%1.1f%%')

st.pyplot(fig2)

# ==============================
# 3. BAR CHART CAISSONS
# ==============================
st.subheader("Comparaison des caissons")

labels = ['C1', 'C2', 'C3']
values = [C1, C2, C3]

fig3, ax3 = plt.subplots()
ax3.bar(labels, values)
ax3.set_ylabel("Pa")

st.pyplot(fig3)
