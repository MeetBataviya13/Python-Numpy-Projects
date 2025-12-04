import streamlit as st
import numpy as np

# Initialize session state
if 'board' not in st.session_state:
    st.session_state.board = np.zeros([3, 3], int)
if 'current_player' not in st.session_state:
    st.session_state.current_player = 1
if 'game_started' not in st.session_state:
    st.session_state.game_started = False
if 'winner' not in st.session_state:
    st.session_state.winner = None
if 'player1_name' not in st.session_state:
    st.session_state.player1_name = ""
if 'player2_name' not in st.session_state:
    st.session_state.player2_name = ""

def check_winner(b):
    # Check rows and columns
    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return st.session_state.player1_name
    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return st.session_state.player2_name
    
    # Check diagonals
    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return st.session_state.player1_name
    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return st.session_state.player2_name
    
    # Check for draw
    if not 0 in b:
        return "DRAW"
    
    return None

def make_move(row, col):
    if st.session_state.board[row, col] == 0 and st.session_state.winner is None:
        st.session_state.board[row, col] = st.session_state.current_player
        st.session_state.winner = check_winner(st.session_state.board)
        if st.session_state.winner is None:
            st.session_state.current_player = -st.session_state.current_player

def reset_game():
    st.session_state.board = np.zeros([3, 3], int)
    st.session_state.current_player = 1
    st.session_state.winner = None

def new_game():
    reset_game()
    st.session_state.game_started = False
    st.session_state.player1_name = ""
    st.session_state.player2_name = ""

# Page config
st.set_page_config(page_title="Tic-Tac-Toe", page_icon="🎮", layout="centered")

# Custom CSS
st.markdown("""
    <style>
    .stButton button {
        width: 100%;
        height: 80px;
        font-size: 32px;
        font-weight: bold;
    }
    .big-font {
        font-size: 40px !important;
        font-weight: bold;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🎮 Tic-Tac-Toe Game")

# Player name input screen
if not st.session_state.game_started:
    st.markdown("### Enter Player Names")
    
    col1, col2 = st.columns(2)
    
    with col1:
        player1 = st.text_input("Player 1 Name (X)", key="p1_input", placeholder="Enter name")
    
    with col2:
        player2 = st.text_input("Player 2 Name (O)", key="p2_input", placeholder="Enter name")
    
    if st.button("Start Game", use_container_width=True):
        if player1.strip() and player2.strip():
            st.session_state.player1_name = player1.strip()
            st.session_state.player2_name = player2.strip()
            st.session_state.game_started = True
            st.rerun()
        else:
            st.error("Please enter both player names!")

else:
    # Game screen
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"### {st.session_state.player1_name} (X) vs {st.session_state.player2_name} (O)")
    
    with col2:
        if st.button("New Game"):
            new_game()
            st.rerun()
    
    # Display current player or winner
    if st.session_state.winner is None:
        current_name = st.session_state.player1_name if st.session_state.current_player == 1 else st.session_state.player2_name
        symbol = "X" if st.session_state.current_player == 1 else "O"
        st.info(f"**Current Turn:** {current_name} ({symbol})")
    elif st.session_state.winner == "DRAW":
        st.success("🤝 **It's a Draw!**")
    else:
        st.success(f"🎉 **{st.session_state.winner} Wins!**")
    
    # Display board
    st.markdown("---")
    
    symbols = {0: " ", 1: "X", -1: "O"}
    
    for i in range(3):
        cols = st.columns(3)
        for j in range(3):
            with cols[j]:
                cell_value = st.session_state.board[i, j]
                button_label = symbols[cell_value]
                
                if st.button(button_label, key=f"cell_{i}_{j}", use_container_width=True):
                    make_move(i, j)
                    st.rerun()
    
    # Play again button
    if st.session_state.winner is not None:
        st.markdown("---")
        if st.button("Play Again (Same Players)", use_container_width=True):
            reset_game()
            st.rerun()