import streamlit as st
from main import GerenciadorUsuarios

gerenciador_usuarios = GerenciadorUsuarios()

# CONFIGURANDO DASHBOARD
st.set_page_config(
    page_title="Gerenciador Visitas MAMM",
    layout="wide")

st.title("Gerenciador de usuários MAMM")

menu = st.sidebar.selectbox("MENU PRINCIPAL", ['Relatório', 'Inserir usuário'], index=1)

if menu == "Relatório":
    st.header("Relatório")
    
    with st.spinner("Carregando..."):
        usuarios = gerenciador_usuarios.retorna_usuarios()
        st.dataframe(usuarios, hide_index=True)

elif menu == "Inserir usuário":
    st.header("Inserir usuário")

    with st.form("registrar_usuario", clear_on_submit=True):
        nome = st.text_input("Nome:")
        nascimento = st.date_input("Nascimento:", min_value='1900-01-01')
        cpf = st.text_input("CPF:")
        cidade = st.text_input("Cidade:")
        estado = st.text_input("Estado:")
        setor = st.selectbox("Setor:", ["Visita", "Biblioteca", "Produção", "Secretaria"])

        btn_registrar = st.form_submit_button("Inserir usuário")

        if btn_registrar:
            if nome:
                msg = gerenciador_usuarios.insere_usuario(nome, nascimento, cpf, cidade, estado, setor)
                st.success(msg)
            else:
                st.error("Por favor, insira um nome válido.")


