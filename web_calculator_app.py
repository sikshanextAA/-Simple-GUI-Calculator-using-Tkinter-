# web_calculator_app.py (FINAL, ROBUST & RELIABLE VERSION)

import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="Web Calculator", page_icon="🧮", layout="centered")

# --- Session State Initialization ---
if 'expression' not in st.session_state:
    st.session_state.expression = ""

# --- Helper Functions (The Logic) ---
# This is a much cleaner way to organize the code.

def append_to_expression(value):
    """Appends a character from a button click to the expression."""
    st.session_state.expression += value

def evaluate_expression():
    """Calculates the result of the expression."""
    try:
        result = eval(st.session_state.expression)
        st.session_state.expression = str(result)
    except Exception:
        st.session_state.expression = "Error"

def clear_expression():
    """Clears the entire expression."""
    st.session_state.expression = ""

def delete_last_char():
    """Deletes the last character."""
    st.session_state.expression = st.session_state.expression[:-1]
    
def update_expression_from_keyboard():
    """Updates the expression based on keyboard input from the text box."""
    # 'display' is the key of our text_input widget
    st.session_state.expression = st.session_state.display


# --- Main App Interface ---
st.title("🧮 Web Calculator (Final Version)")
st.write("This version uses a more reliable structure and should work perfectly.")

# The text input now uses on_change to capture keyboard typing.
st.text_input(
    "Calculation",
    key="display", # We give the widget a key to access its value
    on_change=update_expression_from_keyboard # This function runs when you type
)

# --- Button Layout ---
col1, col2, col3, col4 = st.columns(4)

# We now use the on_click parameter to call our functions.
# This is the recommended and most reliable method.
with col1:
    st.button("AC", on_click=clear_expression, use_container_width=True, type="primary")
with col2:
    st.button("DEL", on_click=delete_last_char, use_container_width=True)
with col3:
    st.button("%", on_click=append_to_expression, args=('%',), use_container_width=True)
with col4:
    st.button("/", on_click=append_to_expression, args=('/',), use_container_width=True)

# --- Number and Operator Buttons ---
buttons = [
    ("7", "7"), ("8", "8"), ("9", "9"), ("*", "*"),
    ("4", "4"), ("5", "5"), ("6", "6"), ("-", "-"),
    ("1", "1"), ("2", "2"), ("3", "3"), ("+", "+"),
    ("0", "0"), (".", ".")
]

for i in range(0, len(buttons), 4):
    row = st.columns(4)
    for j in range(4):
        if i + j < len(buttons):
            label, value = buttons[i+j]
            row[j].button(
                label,
                on_click=append_to_expression,
                args=(value,), # Pass the button's value to the function
                use_container_width=True
            )

# --- Equals Button ---
st.button("=", on_click=evaluate_expression, use_container_width=True, type="primary")