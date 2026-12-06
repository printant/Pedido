
import streamlit as st
import time
import html
import re

st.set_page_config(
    page_title="Sistema de investigação",
    page_icon="🔐",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #000000;
    color: white;
}

.terminal {
    background: #000000;
    color: #dcdcdc;
    font-family: monospace;
    font-size: 16px;
    line-height: 1.7;
    white-space: pre-wrap;
    tab-size: 4;
    padding: 12px;
    border-radius: 6px;
}
/* Alinhar o prompt e o campo de escrita */
.prompt-row {
    display: flex;
    align-items: center;
    gap: 8px;
    width: 100%;
}

.prompt-arrow {
    color: #00FF00;
    font-family: monospace;
    font-size: 16px;
    white-space: pre;
}
/* Remover completamente a caixa do campo de resposta */
.stTextInput,
.stTextInput > div,
.stTextInput > div > div,
.stTextInput div[data-baseweb="input"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    outline: none !important;
}

/* Texto escrito */
.stTextInput input {
    background: transparent !important;
    color: white !important;
    border: none !important;
    box-shadow: none !important;
    outline: none !important;
    border-radius: 0 !important;
    font-family: monospace !important;
    font-size: 16px !important;
    padding-left: 0 !important;
    caret-color: #00FF00 !important;
}

/* Quando selecionado */
.stTextInput input:focus,
.stTextInput input:active {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* Texto de indicação */
.stTextInput input::placeholder {
    color: #00FF00 !important;
    opacity: 1 !important;
}
</style>
""", unsafe_allow_html=True)


# INICIALIZAÇÃO
if "etapa" not in st.session_state:
    st.session_state.etapa = 0
    st.session_state.mensagens = []
    st.session_state.codigo_index = 0

terminal = st.empty()
entrada = st.empty()


# CORES PYCHARM
def colorir_python(linha):
    escaped = html.escape(linha)

    # Guardar strings antes de colorir outras palavras
    strings = []

    def guardar_string(match):
        strings.append(match.group(0))
        return f"@@STRING{len(strings)-1}@@"

    escaped = re.sub(
        r'&quot;.*?&quot;|&#x27;.*?&#x27;',
        guardar_string,
        escaped
    )

    # Palavras reservadas - roxo
    escaped = re.sub(
        r'\b(import|from|while|if|else|elif|break|in|and|or|not)\b',
        r'<span style="color:#C586C0">\1</span>',
        escaped
    )

    # Valores especiais - azul
    escaped = re.sub(
        r'\b(True|False|None)\b',
        r'<span style="color:#569CD6">\1</span>',
        escaped
    )

    # Funções - amarelo
    escaped = re.sub(
        r'\b(print|input|sleep|strip|lower)\b',
        r'<span style="color:#DCDCAA">\1</span>',
        escaped
    )

    # Recuperar strings - laranja
    for i, string in enumerate(strings):
        string_colorida = string.replace(
            r'\n',
            '<span style="color:#4EC9B0">\\n</span>'
        )

        escaped = escaped.replace(
            f"@@STRING{i}@@",
            f'<span style="color:#CE9178">{string_colorida}</span>'
        )

    return escaped


# ATUALIZAR TERMINAL
def atualizar():
    linhas = []

    for mensagem in st.session_state.mensagens:
        if mensagem.strip():
            linha = colorir_python(mensagem)

            # Preservar a indentação
            espacos = len(mensagem) - len(mensagem.lstrip(" "))

            linha = "&nbsp;" * espacos + linha.lstrip(" ")

            linhas.append(linha)
        else:
            linhas.append("&nbsp;")

    texto = "<br>".join(linhas)

    terminal.markdown(
        f'<div class="terminal">{texto}</div>',
        unsafe_allow_html=True
    )

def escrever(texto, espera=0):
    time.sleep(espera)
    st.session_state.mensagens.append(texto)
    st.session_state.mensagens.append("")
    atualizar()


# ETAPA 1 — INTRODUÇÃO
if st.session_state.etapa == 0:
    st.session_state.etapa = -1

    escrever("\nA iniciar o sistema...", 5)

    escrever("\nA procurar...", 5)

    escrever(
        "\nPessoa encontrada: Édi de Ari Alves Figueiras", 2
    )

    escrever(
        "\nO sistema exige uma confirmação de identidade.\n", 2
    )

    st.session_state.etapa = 1


# ETAPA 2 — PALAVRA SECRETA
def verificar_identidade():
    resposta = st.session_state.identidade.strip().lower()

    if resposta == "joca":
        st.session_state.mensagens.append(
            "\nA analisar relacionamento..."
        )
        st.session_state.etapa = 2

    else:
        st.session_state.mensagens.append(
            "Tenta outra vez\n"
        )

    st.session_state.identidade = ""

# ETAPA 3 — CÓDIGO PYTHON

codigo = [
    'time.sleep(2)',
    '',
    'print("\\nEstado atual: Existem assuntos por resolver.\\n")',
    'time.sleep(2)',
    '',
    'print("\\nA iniciar protocolo de renovação...\\n")',
    'time.sleep(2)',
    '',
    'print("\\nAVISO: Foi detetado um sentimento impossível de apagar.\\n")',
    'time.sleep(3)',
    '',
    'print("\\nPor isso, meu amor...\\n")',
    'time.sleep(2)',
    '',
    'print("\\nDesta vez, o QR Code é meu.\\n")',
    'time.sleep(2)',
    '',
    'print("\\nE o pedido também.\\n")',
    'time.sleep(3)',
    '',
    'while True:',
    '    pedido = input("\\nQueres namorar comigo?\\n").strip().lower()',
    '',
    '    if pedido == "sim":',
    '        print("\\nÉ oficial!\\n")',
    '        break',
    '',
    '    elif pedido == "não":',
    '        print("\\nO meu coração fica apertado.️..\\n")',
    '',
    '    else:',
    '        print("\\nResposta inválida\\n")'
]

# MOSTRAR TERMINAL E CAMPO DE IDENTIDADE
atualizar()

if st.session_state.etapa == 1:

    st.markdown(
        '<p style="color:white; font-family:monospace; '
        'font-size:17px;">Completa: Juro</p>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([0.035, 0.965], gap="small")

    with col1:
        st.markdown(
            '<p style="color:#00FF00; font-family:monospace; '
            'font-size:16px; margin-top:5px;">-&gt;</p>',
            unsafe_allow_html=True
        )

    with col2:
        st.text_input(
            "Resposta",
            key="identidade",
            on_change=verificar_identidade,
            placeholder="",
            label_visibility="collapsed"
        )
        

# DEPOIS DE ACERTAR A PALAVRA SECRETA
if st.session_state.etapa == 2:

    entrada.empty()

    st.session_state.etapa = -1

    atualizar()

    time.sleep(1)

    for linha in codigo:
        st.session_state.mensagens.append(linha)
        atualizar()
        time.sleep(1.5)

    st.session_state.etapa = 3

    st.rerun()


# ETAPA 4 — PERGUNTA FINAL
def verificar_pedido():

    resposta = st.session_state.resposta.strip().lower()

    if resposta == "sim":
        st.session_state.etapa = 4

    elif resposta == "não":
        st.session_state.mensagens.append(
            "O meu coração fica apertado..."
        )

    else:
        st.session_state.mensagens.append(
            "Resposta inválida"
        )

    st.session_state.resposta = ""

atualizar()


# CAMPO DA PERGUNTA FINAL
if st.session_state.etapa == 3:

    col1, col2 = st.columns([0.035, 0.965], gap="small")

    with col1:
        st.markdown(
            '<p style="color:#00FF00; font-family:monospace; '
            'font-size:16px; margin-top:5px;">-&gt;</p>',
            unsafe_allow_html=True
        )

    with col2:
        st.text_input(
            "Resposta",
            key="resposta",
            on_change=verificar_pedido,
            placeholder="",
            label_visibility="collapsed"
        )

# ETAPA 5 — RESPOSTA FINAL
if st.session_state.etapa == 4:

    escrever("\nA processar resposta...", 1.5)
    escrever("Relacionamento atualizado com sucesso.", 1.5)
    escrever("Novo estado: NAMORADOS!", 2)

    st.markdown("""
    <div style="text-align:center; padding:25px;">
        <h1 style="color:#ff8fab;"></h1>
        <h3 style="color:white;">
        </h3>
        <p style="color:#ff8fab;">
        </p>
    </div>
    """, unsafe_allow_html=True)
