import os
import uuid
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.agent_toolkits import create_sql_agent
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory


st.set_page_config(
    page_title="SQL Chatbot",
    page_icon="💬",
    layout="centered",
    initial_sidebar_state="collapsed",
)


st.markdown(
    """
    <style>
    /* Import Google font */
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'Roboto', sans-serif;
    }

    /* Chat bubbles */
    .chat-row {
        display: flex;
        margin-bottom: 1rem;
    }
    .chat-bubble {
        padding: 0.8rem 1.2rem;
        border-radius: 1rem;
        max-width: 70%;
        word-wrap: break-word;
    }
    .user {
        background-color: #DCF8C6;
        margin-left: auto;
        color: #000;
        box-shadow: 0 1px 2px rgba(0,0,0,0.15);
    }
    .bot {
    background-color: #f1f3f5; /* light grey */
    color: #1f1f1f;            /* keep dark text */
    border: 1px solid #e2e8f0;
    box-shadow: 0 1px 2px rgba(0,0,0,0.1);
}

    /* Scroll container */
    .chat-container {
        height: 65vh;
        overflow-y: auto;
        padding: 1rem 0;
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource(show_spinner=False)
def init_agent():
    """One-time setup of the LangChain agent and memory."""
    # --- SQL DB ---
    engine = create_engine("sqlite:///devices.db", pool_pre_ping=True)

    if not os.path.exists("data.csv"):
        st.error("❌ Data.csv not found in working directory.")
        st.stop()

    df = pd.read_csv("data.csv",low_memory=False)
    df.to_sql("devices", engine, index=False, if_exists="replace")
    db = SQLDatabase(engine=engine)

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        openai_api_key=os.getenv("OPENAI_API_KEY"),
    )
    toolkit = SQLDatabaseToolkit(db=db, llm=llm)
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

    agent = create_sql_agent(
        llm=llm,
        toolkit=toolkit,
        agent_type="openai-tools",
        memory=memory,
        verbose=True,
    )
    return agent


def display_chat_history():
    """Render chat messages from session state."""
    container = st.container()
    with container:
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        for msg in st.session_state["messages"]:
            if msg["role"] == "user":
                st.markdown(
                    f'<div class="chat-row"><div class="chat-bubble user">{msg["content"]}</div></div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f'<div class="chat-row"><div class="chat-bubble bot">{msg["content"]}</div></div>',
                    unsafe_allow_html=True,
                )
        st.markdown("</div>", unsafe_allow_html=True)



if "messages" not in st.session_state:
    st.session_state["messages"] = []

if "agent" not in st.session_state:
    with st.spinner("Spinning up the agent…"):
        st.session_state["agent"] = init_agent()


st.markdown(
    """
    <h1 style='text-align: center; margin-bottom: 0.5rem;'>
        💬 SQL Chatbot
    </h1>
    <p style='text-align: center; color: #666; margin-top: 0;'>
        Ask anything about the <code>devices</code> dataset.
    </p>
    """,
    unsafe_allow_html=True,
)


display_chat_history()


with st.form(key="chat_form", clear_on_submit=True):
    cols = st.columns([8, 1])
    user_input = cols[0].text_input(
        "Your message:",
        placeholder="Type something…",
        label_visibility="collapsed",
    )
    send = cols[1].form_submit_button("➤")

if send and user_input.strip():
    st.session_state["messages"].append({"role": "user", "content": user_input})

    try:
        answer = st.session_state["agent"].run({"input": user_input})
    except Exception as e:
        answer = f"⚠️ Sorry, something went wrong: {e}"

    st.session_state["messages"].append({"role": "assistant", "content": answer})

    st.rerun()