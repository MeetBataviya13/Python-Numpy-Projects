# 🎮 Tic-Tac-Toe Game with Streamlit and Numpy

A simple and interactive Tic-Tac-Toe game built using Python, Streamlit, and NumPy. This game allows two players to compete with custom usernames instead of traditional X and O labels.

## 🌟 Features

- **Custom Player Names**: Players can enter their own names instead of being labeled as X and O
- **Interactive UI**: Clean and responsive user interface built with Streamlit
- **Real-time Updates**: Game board updates instantly after each move
- **Winner Detection**: Automatically detects wins (rows, columns, diagonals) and draws
- **Play Again Options**:
  - Play again with the same players
  - Start a new game with different players
- **Turn Indicator**: Shows which player's turn it is with their name and symbol

## 📋 Prerequisites

Before running this game, make sure you have Python installed on your system. This project requires:

- Python 3.7 or higher
- pip (Python package installer)

## 🚀 Installation

1. **Clone the repository**

   ```bash
    git clone https://github.com/MeetBataviya13/Python-Numpy-Projects.git
    cd python-numpy-projects/tic-tac-toe
   ```

2. **Install required packages**

   ```bash
   pip install streamlit numpy
   ```

   Or use the requirements.txt file:

   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

1. **Run the application**

   ```bash
   streamlit run main_stream.py
   ```

2. **Play the game**
   - Enter names for Player 1 and Player 2
   - Click "Start Game"
   - Players take turns clicking on empty cells
   - The game will announce the winner or if it's a draw
   - Choose to play again or start a new game

## 📁 Project Structure

```
tic-tac-toe/
├── main_cli.py           #Main cli game file
├── main_stream.py          # Main game file
├── requirements.txt      # Python dependencies
└── README.md            # Project documentation
```

## 🎯 How to Play

1. **Starting the Game**: Enter both player names and click "Start Game"
2. **Making Moves**: Click on any empty cell to place your symbol
3. **Winning**: Get three of your symbols in a row (horizontally, vertically, or diagonally)
4. **Draw**: If all cells are filled and no one wins, the game ends in a draw

## 🛠️ Technologies Used

- **Python**: Core programming language
- **Streamlit**: Web application framework for the UI
- **NumPy**: Numerical computing library for board management

## 🤝 Contributing

Contributions are welcome! If you'd like to improve this project:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/improvement`)
3. Make your changes
4. Commit your changes (`git commit -am 'Add new feature'`)
5. Push to the branch (`git push origin feature/improvement`)
6. Create a Pull Request

## 📝 Future Enhancements

- [ ] Add score tracking across multiple games
- [ ] Implement AI opponent option
- [ ] Add different board sizes (4x4, 5x5)
- [ ] Include sound effects and animations
- [ ] Add game history and replay functionality
- [ ] Implement online multiplayer


## 📝 Screenshots
<img width="857" height="421" alt="Screenshot 2025-12-07 233532" src="https://github.com/user-attachments/assets/9b8e3898-7c98-460d-b247-4cc509a11d46" />
<img width="890" height="883" alt="Screenshot 2025-12-07 233517" src="https://github.com/user-attachments/assets/728e5561-1fe8-4749-b20d-2f14a9122845" />

## 📄 License

This project is open source and available for educational purposes only. Feel free to use, modify, and learn from this code for educational projects and personal learning.

**Educational Use Only** - This project is intended for learning and educational purposes.

## 👨‍💻 Author

Meet Bataviya

- GitHub: [@MeetBataviya13](https://github.com/MeetBataviya13)

**Enjoy the game! 🎉**

If you found this project helpful, please consider giving it a ⭐ on GitHub!
