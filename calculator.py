import streamlit as st

st.set_page_config(page_title="Calculator", page_icon="🧮", layout="centered")

st.markdown("""
<style>
    .stApp { background-color: #1e1e2e; }
    div[data-testid="stVerticalBlock"] { gap: 0.3rem; }
    .display {
        background: #11111b;
        color: #cdd6f4;
        font-size: 2.5rem;
        font-family: 'Courier New', monospace;
        text-align: right;
        padding: 20px 24px;
        border-radius: 12px;
        margin-bottom: 16px;
        min-height: 80px;
        border: 1px solid #313244;
        word-break: break-all;
    }
    div[data-testid="column"] button {
        width: 100% !important;
        height: 64px !important;
        font-size: 1.3rem !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        border: none !important;
        cursor: pointer !important;
        transition: opacity 0.15s !important;
    }
</style>
""", unsafe_allow_html=True)

# Session state
if "display" not in st.session_state:
    st.session_state.display = "0"
if "expression" not in st.session_state:
    st.session_state.expression = ""
if "new_number" not in st.session_state:
    st.session_state.new_number = True

def press(val):
    if val == "C":
        st.session_state.display = "0"
        st.session_state.expression = ""
        st.session_state.new_number = True

    elif val == "⌫":
        if len(st.session_state.display) > 1:
            st.session_state.display = st.session_state.display[:-1]
        else:
            st.session_state.display = "0"

    elif val == "=":
        try:
            expr = st.session_state.expression + st.session_state.display
            result = eval(expr)
            # Clean up float display
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            st.session_state.display = str(result)
            st.session_state.expression = ""
            st.session_state.new_number = True
        except:
            st.session_state.display = "Error"
            st.session_state.expression = ""
            st.session_state.new_number = True

    elif val in ["+", "-", "×", "÷"]:
        op_map = {"×": "*", "÷": "/"}
        op = op_map.get(val, val)
        st.session_state.expression += st.session_state.display + op
        st.session_state.new_number = True
        st.session_state.display = "0"

    elif val == ".":
        if "." not in st.session_state.display:
            st.session_state.display += "."
        st.session_state.new_number = False

    else:  # digit
        if st.session_state.new_number or st.session_state.display == "0":
            st.session_state.display = val
            st.session_state.new_number = False
        else:
            st.session_state.display += val

# Title
st.markdown("<h2 style='text-align:center; color:#cdd6f4; font-family:sans-serif; margin-bottom:12px;'>🧮 Calculator</h2>", unsafe_allow_html=True)

# Display
full_expr = st.session_state.expression + st.session_state.display
st.markdown(f"<div class='display'>{full_expr}</div>", unsafe_allow_html=True)

# Button layout
buttons = [
    ["C", "⌫", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "", "="],
]

for row in buttons:
    cols = st.columns(4)
    for i, val in enumerate(row):
        if val == "":
            continue
        with cols[i]:
            # Color coding
            if val in ["÷", "×", "-", "+"]:
                st.button(val, key=f"btn_{val}", on_click=press, args=(val,), use_container_width=True, type="primary")
            elif val in ["C", "⌫", "%"]:
                st.button(val, key=f"btn_{val}", on_click=press, args=(val,), use_container_width=True)
            elif val == "=":
                st.button(val, key="btn_eq", on_click=press, args=("=",), use_container_width=True, type="primary")
            else:
                st.button(val, key=f"btn_{val}", on_click=press, args=(val,), use_container_width=True)
