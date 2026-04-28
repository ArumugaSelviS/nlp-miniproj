# Tamil NLP App - Setup Instructions

## 📋 Prerequisites

- Python 3.8+
- pip package manager
- Modern web browser (Chrome, Firefox, etc.)

## 🚀 Installation & Setup

### 1. Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** The first time you run the application, it will automatically download the Stanza Tamil language model (~500MB). This may take a few minutes.

### 3. Run the Backend Server

```bash
python backend.py
```

You should see output like:
```
==================================================
TAMIL LINGUISTIC ENGINE API (VER 16.0)
==================================================
Flask server starting on http://localhost:5000
==================================================
```

### 4. Open the Frontend

Open your browser and navigate to:
```
file:///path/to/tamil-nlp-app/tamil-nlp-app/grammar.html
```

Or open the HTML file directly by double-clicking `grammar.html`.

## 📝 Usage

1. **Check Grammar:**
   - Enter Tamil text in the textarea
   - Click "சரிபார்" (Check) button
   - The engine will analyze and suggest corrections

2. **Features:**
   - Person-Number-Gender (PNG) agreement checking
   - Verb tense detection and conjugation
   - Case marking for motion verbs
   - Noun predicate agreement

## 🔧 Troubleshooting

### Connection Error
**Problem:** "Cannot connect to service"

**Solution:**
1. Ensure Flask backend is running on port 5000
2. Check if port 5000 is not blocked by firewall
3. Try running: `python backend.py`

### CORS Error
**Problem:** CORS policy blocked request

**Solution:**
- Flask-CORS is enabled by default in backend.py
- Ensure `flask-cors` is installed: `pip install flask-cors`

### Stanza Model Error
**Problem:** "Model not found"

**Solution:**
1. The model downloads automatically on first run
2. If it fails, manually download:
   ```bash
   python -c "import stanza; stanza.download('ta')"
   ```
3. Ensure you have stable internet connection

### Port Already in Use
**Problem:** "Address already in use"

**Solution:**
- Change the port in `backend.py` from 5000 to another port (e.g., 5001)
- Update the API URL in `js/app.js` to match

## 📊 Project Structure

```
tamil-nlp-app/
├── backend.py                 # Flask API server
├── requirements.txt           # Python dependencies
├── SETUP.md                   # This file
├── tamil-nlp-app/
│   ├── grammar.html          # Main interface
│   ├── index.html
│   ├── login.html
│   ├── profile.html
│   ├── signup.html
│   ├── summary.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── app.js            # Updated with API calls
│       ├── auth.js
│       └── keyboard.js
```

## 🔌 API Endpoints

### Check Grammar
- **URL:** `/api/check-grammar`
- **Method:** POST
- **Body:** `{"text": "தமிழ் வாக்கியம்"}`
- **Response:**
  ```json
  {
    "status": "success",
    "message": "✅ எந்த பிழையும் கண்டறியப்படவில்லை"
  }
  ```
  OR
  ```json
  {
    "status": "error",
    "original": "...",
    "suggestion": "...",
    "reason": "..."
  }
  ```

### Health Check
- **URL:** `/api/health`
- **Method:** GET
- **Response:** `{"status": "ok", "message": "Tamil NLP Engine is running"}`

## 🛑 Stopping the Server

Press `Ctrl+C` in the terminal where Flask is running.

## 📱 Notes

- The app is optimized for Tamil text input
- Keyboard shortcuts available in the UI
- User data is stored locally in browser (localStorage)
- No data is sent to external servers

## 🤝 Support

For issues or questions, check the console for error messages:
1. Open Developer Tools (F12 in browser)
2. Check Console tab for error messages
3. Check Flask terminal for backend errors
