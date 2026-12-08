from datetime import datetime
from uuid import uuid4

sessions = {}
history_session = {}

def format_new_message(message, role):
    return {"role" : role, "content": message}

def create_session(initial_msg):
    global sessions
    session_id = f"{uuid4()}:{datetime.now()}"
    update_history_session(session_id,initial_msg)
    sessions[session_id] = {}
    return session_id

def update_history_session(session_id, initial_msg):
    global history_session
    history_session[f"{datetime.now().strftime("%d/%m/%Y %H:%M")} : {initial_msg}"] = session_id
    return history_session

def get_history():
    return history_session

def get_session(option_id):
    option_id = option_id - 1
    list_options = list(history_session)
    if option_id > len(list_options):
        return "Não tem sessão dentro dessa opção"
    selected_option = list_options[option_id]
    session_id = history_session[selected_option]
    return sessions[session_id]

def add_message(session, message, role):
    messages = session.get("messages", [])
    messages.append(format_new_message(message, role))
    session["message"] = messages
    return session