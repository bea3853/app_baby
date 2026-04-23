import streamlit as st

# Classe base
class Linguagem:
    def executar(self):
        return "Executando código..."

# Classes filhas (polimorfismo)
class Python(Linguagem):
    def executar(self):
        return "Python: interpretando script com facilidade 🐍"

class JavaScript(Linguagem):
    def executar(self):
        return "JavaScript: rodando no navegador 🌐"

class C(Linguagem):
    def executar(self):
        return "C: compilando código para alta performance ⚙️"


# Interface Streamlit
st.title("Demo POO - Polimorfismo")
st.write("Escolha uma linguagem para ver o comportamento do mesmo método.")

opcao = st.selectbox(
    "Escolha a linguagem:",
    ["Python", "JavaScript", "C"]
)

# Criando objeto de forma dinâmica
if opcao == "Python":
    linguagem = Python()
elif opcao == "JavaScript":
    linguagem = JavaScript()
else:
    linguagem = C()

# Chamando o mesmo método (polimorfismo)
st.subheader("Resultado:")
st.success(linguagem.executar())
