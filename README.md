# ⚡ Gen-Z Comic Flow

Turn your boring Python code into a **vibrant, comic-style flowchart** that actually passes the vibe check.

## 🧐 What is this?
This is a web application that takes Python source code and visualizes its logic as a vertical comic strip. Instead of boring technical diagrams, you get:
- **Hand-drawn style panels** 🎨
- **Gen-Z slang explanations** (No cap) 🧢
- **Visual flow tracking** for loops and conditions 🔄

## 🚀 Features
- **Static Analysis:** Uses Python's native `ast` module to read code safely (no execution).
- **Vibe-Based Explanations:** Converts `x = 5` into "Secure the Bag 💰".
- **Comic UI:** Custom CSS that mimics hand-drawn sketch boxes.
- **Privacy First:** Logic runs locally; your code isn't stored in a database.

## 🛠️ Project Architecture
The project is a lightweight Flask app with no database requirements.

### Backend (Python)
- **`app.py`**: The Flask server. Handles the `/generate` endpoint.
- **`ast_parser.py`**: The brain. Traverses the Python Abstract Syntax Tree to extract logic nodes.
- **`explainer.py`**: The personality. Translates technical steps into fun, slang-filled descriptions.

### Frontend (HTML/CSS/JS)
- **`templates/index.html`**: The single-page interface.
- **`static/style.css`**: Tailwind CSS + Custom CSS for the "sketchy" comic look.
- **`static/script.js`**: Fetches the JSON flow and renders the comic panels dynamically.

## 💻 How to Run Locally

1. **Prerequisites**
   - Python 3.x installed.

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the App**
   ```bash
   python app.py
   ```

4. **View in Browser**
   Go to `http://localhost:5000`

## 📝 Example Code to Try
Paste this into the editor to see the magic:

```python
def check_weekend(day):
    mood = 0
    print("Checking calendar...")
    
    if day == "Saturday":
        mood = 100
        return "Party Time"
    elif day == "Sunday":
        mood = 50
        return "Chill"
    else:
        return "Grind"
```

## ⚠️ Notes
- This is a **Side Project** intended for educational visualization.
- It parses logic structure (If/Else/Loops) but does not execute the code, so runtime errors won't appear here, only syntax errors.

---
*Built with Python, Flask, and minimal Javascript.*
