import streamlit as st
import json
from datetime import datetime

# ------------------------------------------------------
# TEXTOS DE BASE E FUNÇÕES DE ADAPTAÇÃO
# ------------------------------------------------------

SIMPLIFY_DICT = {
    "implementação": "como fazer",
    "arquitetura": "estrutura",
    "garantir": "fazer com que",
    "acessibilidade": "facilidade de acesso",
    "inclusão": "participação",
}


def simplify_text(text, level="medium"):
    """Simplifica o texto substituindo palavras difíceis e reduzindo tamanho."""
    for k, v in SIMPLIFY_DICT.items():
        # Usa .lower() para garantir que a substituição seja feita independentemente de maiúsculas/minúsculas
        # para a chave de implementação, mas mantendo a capitalização da primeira palavra no texto
        # (A adaptação original não lida com maiúsculas/minúsculas de forma robusta, mas vamos manter o código o mais próximo do original)
        text = text.replace(k, v)

    if level == "low":
        return text[:200] + "..."

    if len(text) > 300:
        return text[:300] + "..."

    return text


def adapt_title(title, literacy):
    """Adapta o título conforme o nível de alfabetização."""
    if literacy == "Básico":
        return title[:40] + "..."
    return title


def generate_alt(image_name, culture):
    """Gera ALT dinâmico."""
    return f"Descrição da imagem adaptada para a cultura {culture}: {image_name}"


# ------------------------------------------------------
# CONTEÚDO BASE (PODERIA VIR DO DATAVERSE/SHAREPOINT)
# ------------------------------------------------------

CONTENT = {
    "title": "Implementação da Arquitetura de Conteúdo Adaptativo e Inclusivo",
    "text": (
        "Esta seção descreve a implementação da arquitetura que permite a "
        "adaptação automática de conteúdos conforme a realidade sociocultural "
        "dos usuários, garantindo inclusão e acessibilidade sem sacrificar equidade. "
        "A arquitetura combina PowerApps, Dataverse, Azure Cognitive Services e Application Insights."
    ),
    "transcription": "Transcrição automática disponível.",
    "image": "https://picsum.photos/500/300"
}

# ------------------------------------------------------
# CONFIGURAÇÃO DO STREAMLIT
# ------------------------------------------------------

st.set_page_config(
    page_title="Plataforma de Conteúdo Adaptativo",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Plataforma de Conteúdo Adaptativo e Inclusivo")

# ------------------------------------------------------
# INICIALIZAR SESSÕES
# ------------------------------------------------------

if "preferences" not in st.session_state:
    st.session_state.preferences = {}

if "logs" not in st.session_state:
    st.session_state.logs = []


# ------------------------------------------------------
# MENU LATERAL
# ------------------------------------------------------

menu = st.sidebar.radio(
    "Navegação",
    [
        "Tela 1 – Preferências",
        "Tela 2 – Conteúdo Adaptado",
        "Tela 3 – Governança"
    ]
)

# ------------------------------------------------------
# TELA 1 – PREFERÊNCIAS
# ------------------------------------------------------

if menu == "Tela 1 – Preferências":

    st.header("🧑‍💻 Preferências do Usuário")

    culture = st.selectbox("Selecione a Cultura", ["Brasil", "Portugal", "México", "Estados Unidos"])
    language = st.selectbox("Idioma Preferencial", ["Português", "Inglês", "Espanhol"])
    literacy = st.selectbox("Nível de Alfabetização", ["Básico", "Intermediário", "Avançado"])

    st.subheader("Acessibilidade")
    contrast = st.checkbox("Ativar Alto Contraste")
    large_text = st.checkbox("Ativar Texto Ampliado")

    if st.button("Salvar Preferências"):
        prefs = {
            "culture": culture,
            "language": language,
            "literacy": literacy,
            "accessibility": {
                "contrast": contrast,
                "large_text": large_text,
            },
            "updated_at": datetime.utcnow().isoformat()
        }

        st.session_state.preferences = prefs

        st.session_state.logs.append({
            "event": "preferences_updated",
            "preferences": prefs,
            "timestamp": datetime.utcnow().isoformat()
        })

        st.success("Preferências salvas com sucesso!")

    st.subheader("Resumo das Preferências")
    # Exibe JSON formatado, mas lida com o caso de não haver preferências ainda.
    if st.session_state.preferences:
        st.json(st.session_state.preferences)
    else:
        st.info("Nenhuma preferência salva ainda.")


# ------------------------------------------------------
# TELA 2 – CONTEÚDO ADAPTADO
# ------------------------------------------------------

elif menu == "Tela 2 – Conteúdo Adaptado":

    st.header("📘 Conteúdo Adaptado ao Usuário")

    if not st.session_state.preferences:
        st.warning("⚠️ Você precisa configurar suas preferências na Tela 1 antes de continuar.")
        # Removido st.stop() para permitir que a mensagem seja exibida antes de parar.
    else:
        prefs = st.session_state.preferences

        # Aplicar regras
        adapted_title = adapt_title(CONTENT["title"], prefs["literacy"])
        adapted_text = simplify_text(
            CONTENT["text"],
            level="low" if prefs["literacy"] == "Básico" else "medium"
        )
        alt_text = generate_alt("imagem_exemplo", prefs["culture"])

        st.subheader(adapted_title)
        st.image(CONTENT["image"], caption=alt_text)

        st.write("### 📝 Texto Adaptado")
        st.write(adapted_text)

        st.write("### 🎧 Legenda / Transcrição")
        st.info(CONTENT["transcription"])

        if st.button("▶ Ouvir (Simulado)"):
            st.success("Função de áudio TTS simulada. Azure Speech poderia ser integrado aqui.")

        rules = {
            "culture_rule": prefs["culture"],
            "literacy_rule": prefs["literacy"],
            "language_rule": prefs["language"],
            "accessibility": prefs["accessibility"],
            "applied_transformations": [
                "simplify_text",
                "adapt_title",
                "generate_alt"
            ]
        }

        st.subheader("Regras Aplicadas (JSON)")
        st.json(rules)

        st.session_state.logs.append({
            "event": "content_adapted",
            "rules": rules,
            "timestamp": datetime.utcnow().isoformat()
        })


# ------------------------------------------------------
# TELA 3 – GOVERNANÇA
# ------------------------------------------------------

elif menu == "Tela 3 – Governança":

    st.header("⚖️ Equidade e Governança")
    
    # Verifica se há preferências salvas para evitar erro de .get() em um dict vazio
    if st.session_state.preferences:
        indicators = {
            "WCAG": "Compatível (Simulação)",
            "TTS Disponível": True,
            "Contraste Ativado": st.session_state.preferences.get("accessibility", {}).get("contrast", False)
        }
        
        st.subheader("Indicadores de Acessibilidade")
        st.json(indicators)
    else:
        st.warning("⚠️ Configure as preferências na Tela 1 para ver os indicadores de governança relacionados à acessibilidade.")

    st.subheader("📜 Logs da Adaptação (últimos 15)")
    if st.session_state.logs:
        st.json(st.session_state.logs[-15:])
    else:
        st.info("Nenhum log registrado ainda.")
