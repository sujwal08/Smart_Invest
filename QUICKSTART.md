# 🚀 SmartInvest Quick Start Guide

## ⚡ Fast Setup (3 Steps)

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Setup Database
```bash
python manage.py migrate
```

### 3️⃣ Run Server
```bash
python manage.py runserver
```

**OR use the quick start script:**
```bash
./run.sh
```

Then open: **http://127.0.0.1:8000/**

---

## 📱 Try These Queries

**Stock Prices:**
- "Price of AAPL"
- "NEPSE price"
- "How much is TSLA?"

**Compare:**
- "Compare AAPL vs TSLA"

**Summary:**
- "NEPSE summary"

---

## 🎯 What You'll See

### Landing Page
- 💰 SmartInvest header
- 4 suggestion chips for quick queries
- Chat interface with welcome message
- Input box at bottom

### Features
- ✅ Dark fintech theme (purple/blue gradients)
- ✅ Smooth animations and typing indicators
- ✅ Real-time stock prices from Yahoo Finance
- ✅ NEPSE index data and statistics
- ✅ Stock comparison capability
- ✅ Mobile responsive design

---

## 📁 File Overview

| File | Purpose | What to Check |
|------|---------|---------------|
| `chatbot/nlp.py` | Intent detection | Add new query patterns here |
| `market/yahoo.py` | Global stocks | Yahoo Finance integration |
| `market/nepse_csv.py` | NEPSE data | CSV parsing logic |
| `templates/chat.html` | UI structure | HTML layout |
| `static/css/chat.css` | Styling | Colors, fonts, animations |
| `static/js/chat.js` | Interactivity | Message sending/receiving |

---

## 🔍 Testing Components

### Test NLP Processing
```bash
cd SmartInvest
export DJANGO_SETTINGS_MODULE=smartinvest.settings
python -c "from chatbot.nlp import process_message; print(process_message('Price of AAPL'))"
```

### Test NEPSE CSV
```bash
export DJANGO_SETTINGS_MODULE=smartinvest.settings
python -c "from market.nepse_csv import get_nepse_summary; print(get_nepse_summary())"
```

### Test Yahoo Finance
```bash
python -c "from market.yahoo import get_global_stock_price; print(get_global_stock_price('AAPL'))"
```

---

## 🐛 Common Issues

### 1. Port 8000 in use
```bash
python manage.py runserver 8001
```

### 2. Module not found
```bash
pip install -r requirements.txt --upgrade
```

### 3. Static files not loading
```bash
python manage.py collectstatic
```

### 4. CSV not found error
Check that `data/nepse.csv` exists in project root

---

## 🎨 Customization Quick Tips

### Change Colors (static/css/chat.css)
```css
Line 12: Body background gradient
Line 121: Suggestion chip colors
Line 293: User message bubble color
Line 307: Bot message bubble style
```

### Add New Query Pattern (chatbot/nlp.py)
```python
# Around line 30, add your pattern
if 'your keyword' in msg_lower:
    return "Your custom response"
```

### Modify Suggestion Chips (templates/chat.html)
```html
<!-- Around line 23 -->
<button class="suggestion-chip" data-query="Your query text">
    🎯 Your Label
</button>
```

---

## 📊 Understanding the Flow

```
User types "Price of AAPL"
    ↓
JavaScript captures input (chat.js)
    ↓
POST request to /api/chat/
    ↓
Django views.py receives request
    ↓
nlp.py identifies "price query" intent
    ↓
Extracts symbol "AAPL"
    ↓
yahoo.py fetches data from Yahoo Finance
    ↓
Returns formatted response
    ↓
JavaScript displays in chat bubble
```

---

## 🎓 Learning Focus Areas

**Backend:**
- Django URL routing (`urls.py`)
- View functions (`views.py`)
- Python regex for NLP (`nlp.py`)
- API integration (`yahoo.py`)
- CSV processing with Pandas (`nepse_csv.py`)

**Frontend:**
- Async/Await for API calls
- DOM manipulation
- CSS animations and transitions
- Responsive design patterns
- Event handling

**Architecture:**
- MVC pattern
- RESTful API design
- Separation of concerns
- Code modularity

---

## 💡 Extension Ideas

1. **Add Chart Visualization**
   - Install Chart.js
   - Display price history graphs

2. **User Authentication**
   - Django auth system
   - Save chat history per user

3. **Real-time Updates**
   - WebSocket integration
   - Live price streaming

4. **Individual NEPSE Stocks**
   - Get NEPSE stock CSV
   - Update nepse_csv.py logic

5. **Portfolio Tracking**
   - Store user holdings
   - Calculate returns

---

## 📞 Getting Help

- **Django Issues:** https://docs.djangoproject.com/
- **yfinance Problems:** https://pypi.org/project/yfinance/
- **Frontend Questions:** https://developer.mozilla.org/

---

**Built with ❤️ as an educational project**
