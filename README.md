# 🕹️ Simple Game Hub
**A high-quality terminal-based gaming suite built with Python.**

[![GitHub](https://img.shields.io/badge/GitHub-Shivam--044-blue?style=flat&logo=github)](https://github.com/Shivam-044)

-----

## 🌟 Overview
Simple Game Hub is a demonstration of **Modular Python Programming**. By separating game logic into a dedicated package, the application remains scalable, readable, and professional.

## 🛠️ Key Features
- **Clean UI:** Uses terminal clearing and structured dividers for a premium feel.
- **Interactive Logic:** Includes simulated "thinking time" for the AI.
- **Robust Architecture:** Follows class-standard Package Architecture.
- **Error Handling:** Validates user input to prevent crashes.

## 📂 Architecture
```bash
.
├──  games/             # Logic Package
│   ├── __init__.py     # Package Initializer
│   ├── rock_paper.py   # RPS Logic
│   └── dice_roll.py    # Dice Game Logic
├── README.md           # Documentation 
└── main.py             # System Entry & Menu Controller
