import streamlit as st

st.title("Dashboard PFE - Réseau Aéraulique")

st.sidebar.header("Paramètres")

debit = st.sidebar.number_input("Débit (m3/h)", value=20000)
perte = st.sidebar.number_input("Perte de charge (Pa)", value=800)

st.write("## Résultats")

col1, col2 = st.columns(2)

col1.metric("Débit", f"{debit} m3/h")
col2.metric("Perte de charge", f"{perte} Pa")

st.write("## Analyse")

if perte > 1000:
    st.warning("Perte élevée ⚠️")
else:
    st.success("Perte acceptable ✅")
