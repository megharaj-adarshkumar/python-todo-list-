# Anti-Gravity To-Do List Application

A full-stack, space-themed To-Do List application built with Flask, SQLite, HTML, CSS, and Jinja2 templates.

## Features
- Secure User Authentication using `bcrypt` and server-side sessions.
- **SQLite-backed Mission Control dashboard** (No external database installation required. Saves directly to `database.sqlite`).
- Stunning "Anti-Gravity" deep space theme featuring:
  - Animated CSS starfield background
  - Glassmorphism floating cards
  - Dynamic neon glow effects
  - Premium Google Fonts (Orbitron and Rajdhani)

## Setup Instructions

1. **Install Python Dependencies**:
   Navigate to the project directory and install the required modules:
   ```bash
   pip install -r requirements.txt
   ```
2. **Launch the Application**:
   Start the Flask backend server. This will automatically generate the local database file:
   ```bash
   python app.py
   ```
3. **Access the Mission Control**:
   Open your web browser and navigate to:
   http://localhost:5000
