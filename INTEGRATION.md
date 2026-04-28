# 🔗 Backend-Frontend Integration Guide

## Overview

Your Tamil NLP engine has been successfully integrated into your frontend! Here's what was done:

---

## 📁 Files Created/Modified

### New Files Created:
1. **`backend.py`** - Flask API server wrapping your Tamil engine
2. **`requirements.txt`** - Python dependencies
3. **`SETUP.md`** - Detailed setup instructions
4. **`run.bat`** - Quick start script for Windows
5. **`run.sh`** - Quick start script for macOS/Linux
6. **`.gitignore`** - Git configuration
7. **`INTEGRATION.md`** - This file

### Files Modified:
1. **`tamil-nlp-app/js/app.js`** - Updated `checkGrammar()` function
2. **`tamil-nlp-app/css/style.css`** - Added error/success message styling

---

## 🔄 How It Works

### Architecture Flow

```
User Types Tamil Text
    ↓
Clicks "சரிபார்" (Check Button)
    ↓
JavaScript calls POST /api/check-grammar
    ↓
Flask receives request at http://localhost:5000
    ↓
Backend processes with Stanza + GoTamilUltimateEngine
    ↓
Returns JSON response (success or error with suggestion)
    ↓
JavaScript displays formatted result in HTML
```

---

## 🔌 API Integration Details

### Endpoint: `/api/check-grammar`

**Location:** Backend sends suggestions from your Python engine

**Frontend Call (in app.js):**
```javascript
const response = await fetch('http://localhost:5000/api/check-grammar', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text: "உங்கள் தமிழ் உரை" })
});
```

**Backend Response Example (Success):**
```json
{
  "status": "success",
  "message": "✅ எந்த பிழையும் கண்டறியப்படவில்லை"
}
```

**Backend Response Example (Error):**
```json
{
  "status": "error",
  "original": "நான் சென்றான்",
  "suggestion": "நான் சென்றேன்",
  "reason": "எழுவாய் 'நான்' (தன்மை) என்பதால் வினைமுற்று 'சென்றேன்' என அமைய வேண்டும்."
}
```

---

## 🎨 Frontend Display

### When Error Found:
The frontend displays:
- 📌 **Original:** Original text
- 💡 **Suggestion:** Corrected text  
- 📚 **Reason:** Explanation (in Tamil)

Styled with red border and light pink background

### When No Error:
Displays:
- ✅ Success message confirming the text is correct

---

## 🚀 Quick Start

### Option 1: Use Quick Start Script (Easiest)

**Windows:**
```bash
double-click run.bat
```

**macOS/Linux:**
```bash
chmod +x run.sh
./run.sh
```

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run backend
python backend.py

# 5. Open grammar.html in browser
```

---

## ⚙️ Configuration

### Changing the Port

If port 5000 is already in use:

**In `backend.py`:**
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Change 5000 to 5001
```

**In `tamil-nlp-app/js/app.js`:**
```javascript
const response = await fetch('http://localhost:5001/api/check-grammar', {
    // Update port from 5000 to 5001
```

---

## 🔍 Debugging

### Check Backend Status

Open in browser: `http://localhost:5000/api/health`

Expected response:
```json
{
  "status": "ok",
  "message": "Tamil NLP Engine is running"
}
```

### View Console Errors

1. Open browser Dev Tools (F12)
2. Go to Console tab
3. Look for error messages when checking grammar

### View Backend Logs

Check the terminal where `python backend.py` is running for:
- Request logs
- Processing logs
- Error messages

---

## 📋 What Each Component Does

| Component | Purpose | Technology |
|-----------|---------|-----------|
| `backend.py` | Flask API server | Python Flask |
| `engine` | NLP processing | Stanza, GoTamilUltimateEngine |
| `grammar.html` | User interface | HTML5 |
| `app.js` | Frontend logic | Vanilla JavaScript |
| `style.css` | Styling | CSS3 with gradients |

---

## 🛠️ Customization

### Add More Grammar Rules

Edit `backend.py` and extend the `GoTamilUltimateEngine` class:

```python
def new_rule(self, text):
    # Your custom grammar checking logic
    pass
```

### Change API Response Format

Modify the JSON response in `/api/check-grammar` endpoint to include additional fields:

```python
return jsonify({
    'status': 'error',
    'original': result['Original'],
    'suggestion': result['Suggestion'],
    'reason': result['Reason'],
    'errorType': 'PNG_MISMATCH',  # Add custom field
    'confidence': 0.95             # Add confidence score
}), 200
```

### Modify Frontend Display

Edit the error display in `app.js` `checkGrammar()` function to match your custom response.

---

## ⚠️ Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Connection refused | Ensure Flask backend is running |
| CORS error | `flask-cors` should handle this automatically |
| "Cannot find module 'stanza'" | Run `pip install stanza` |
| Port 5000 in use | Change port in both backend.py and app.js |
| Large initial delay | Stanza downloads model (~500MB) on first run |

---

## 📊 Performance Notes

- **First Run:** 1-2 minutes (downloads Stanza Tamil model)
- **Subsequent Runs:** < 1 second per request
- **Model Size:** ~500MB on disk
- **API Response Time:** Typically 200-500ms

---

## 🔐 Security Notes

- Frontend communicates only with localhost backend
- No data is sent to external servers
- CORS is restricted to localhost
- No authentication required (can be added if needed)

---

## 📈 Future Enhancements

You can extend this by:

1. **Add Authentication:** User-specific error history
2. **Database:** Store corrections and build learning corpus
3. **Batch Processing:** Process multiple texts at once
4. **WebSocket:** Real-time feedback as user types
5. **Export:** Save corrections to file
6. **Multiple Languages:** Extend to other Indian languages

---

## 📞 Support

For detailed setup instructions, see `SETUP.md`

For API details, see the endpoints documentation in `backend.py`
