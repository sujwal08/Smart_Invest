# SmartInvest - AI Financial Chatbot

A Django-based web chatbot that provides financial information with a sleek fintech-style dark theme UI. Built as an undergraduate-level project demonstrating full-stack web development.

## 🌟 Features

- **Stock Price Queries**: Get real-time prices for global stocks (via Yahoo Finance) and NEPSE index
- **Stock Comparison**: Compare two stocks side-by-side
- **Market Summaries**: View NEPSE market statistics and historical data
- **Interactive Chat UI**: Modern dark theme with typing indicators and smooth animations
- **Suggestion Chips**: Quick-access buttons for common queries

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Internet connection (for Yahoo Finance API)

## 🚀 Installation & Setup

### Step 1: Extract/Navigate to Project Directory

```bash
cd SmartInvest
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Django 4.2.7
- yfinance 0.2.32
- pandas 2.1.3
- requests 2.31.0

### Step 3: Run Database Migrations

```bash
python manage.py migrate
```

This creates the SQLite database (no manual database setup needed).

### Step 4: Start Development Server

```bash
python manage.py runserver
```

The server will start at: **http://127.0.0.1:8000/**

### Step 5: Open in Browser

Navigate to: **http://127.0.0.1:8000/**

You should see the SmartInvest chat interface!

## 📁 Project Structure

```
SmartInvest/
│
├── smartinvest/              # Main Django project settings
│   ├── settings.py           # Project configuration
│   ├── urls.py              # Main URL routing
│   └── wsgi.py              # WSGI configuration
│
├── chatbot/                  # Chatbot application
│   ├── views.py             # View functions (chat page + API)
│   ├── urls.py              # Chatbot URL routes
│   └── nlp.py               # Natural Language Processing logic
│
├── market/                   # Market data handlers
│   ├── yahoo.py             # Yahoo Finance API integration
│   └── nepse_csv.py         # NEPSE CSV data handler
│
├── templates/                # HTML templates
│   └── chat.html            # Main chat interface
│
├── static/                   # Static files
│   ├── css/
│   │   └── chat.css         # Stylesheet (dark theme)
│   └── js/
│       └── chat.js          # Frontend JavaScript
│
├── data/                     # Data files
│   └── nepse.csv            # NEPSE index historical data
│
├── requirements.txt          # Python dependencies
└── manage.py                # Django management script
```

## 💬 How to Use

### Sample Queries

1. **Stock Prices**
   - "Price of AAPL"
   - "TSLA price"
   - "How much is MSFT?"
   - "NEPSE price"

2. **Compare Stocks**
   - "Compare AAPL vs TSLA"
   - "Compare MSFT and GOOGL"

3. **Market Summaries**
   - "NEPSE summary"
   - "Global summary"

4. **Help**
   - "help"
   - Just type anything unclear to see examples

### Using Suggestion Chips

Click any of the suggestion chips at the top:
- 📊 NEPSE Summary
- 💵 Price of AAPL
- ⚖️ Compare Stocks
- ❓ Help

## 🔧 How It Works

### Backend Architecture

1. **Django Framework**
   - Handles HTTP requests and routing
   - Serves HTML templates and static files
   - Provides RESTful API endpoint

2. **Chatbot App** (`chatbot/`)
   - **views.py**: Renders chat page and handles API requests
   - **nlp.py**: Processes user messages using regex pattern matching
   - Intent classification: price query, comparison, summary, help

3. **Market App** (`market/`)
   - **yahoo.py**: Fetches global stock data using `yfinance`
   - **nepse_csv.py**: Reads local NEPSE CSV using `pandas`

### Frontend Architecture

1. **HTML** (`templates/chat.html`)
   - Single-page chat interface
   - Semantic structure with header, messages, and input areas

2. **CSS** (`static/css/chat.css`)
   - Fintech dark theme (purple gradients)
   - Glassmorphism effects (blur, transparency)
   - Responsive design for mobile/tablet
   - Custom scrollbar styling

3. **JavaScript** (`static/js/chat.js`)
   - Handles form submission
   - Sends AJAX requests to `/api/chat/`
   - Updates UI with responses
   - Typing indicator animations
   - Smooth scrolling

### Data Flow

```
User Input → JavaScript → POST /api/chat/ → nlp.py (intent detection)
                                           ↓
                          ← JSON Response ← yahoo.py or nepse_csv.py
                                           ↓
JavaScript → Update UI → Display Message
```

## 📊 NEPSE Data Notes

The included CSV (`data/nepse.csv`) contains **NEPSE Index** historical data, not individual stock prices. The system:
- Supports queries like "NEPSE price" or "NEPSE summary"
- Shows index value, change, high/low, and historical statistics
- Does not support individual NEPSE company stocks (e.g., NABIL, NICA)

To add individual stock support, you would need:
1. CSV with individual stock data (symbol, price, etc.)
2. Update `nepse_csv.py` to search by symbol
3. Enhanced comparison logic

## 🎨 Customization

### Change Color Theme

Edit `static/css/chat.css`:

```css
/* Main gradient background */
body {
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
}

/* Accent colors */
.send-button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
```

### Add New Intents

Edit `chatbot/nlp.py`:

```python
def process_message(message):
    msg_lower = message.lower()
    
    # Add your new intent here
    if 'your keyword' in msg_lower:
        return your_handler_function()
    
    # ... rest of code
```

### Modify Suggestion Chips

Edit `templates/chat.html`:

```html
<button class="suggestion-chip" data-query="Your query">
    🔥 Your Label
</button>
```

## 🐛 Troubleshooting

### Port Already in Use

```bash
# Use a different port
python manage.py runserver 8001
```

### Module Import Errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### NEPSE CSV Not Found

Ensure `data/nepse.csv` exists in the project root. The path is defined in `market/nepse_csv.py`:

```python
CSV_PATH = os.path.join(settings.BASE_DIR, 'data', 'nepse.csv')
```

### Yahoo Finance API Timeout

This is usually temporary. Yahoo Finance may rate-limit requests. Wait a few seconds and try again.

## 📚 Learning Resources

### Django
- [Official Django Tutorial](https://docs.djangoproject.com/en/4.2/intro/tutorial01/)
- [Django REST Framework](https://www.django-rest-framework.org/)

### Frontend
- [HTML MDN Guide](https://developer.mozilla.org/en-US/docs/Web/HTML)
- [CSS Tricks](https://css-tricks.com/)
- [JavaScript Info](https://javascript.info/)

### APIs
- [yfinance Documentation](https://pypi.org/project/yfinance/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

## 🎓 Key Concepts Demonstrated

1. **Full-Stack Development**
   - Backend: Django (Python)
   - Frontend: HTML/CSS/JavaScript
   - API: RESTful JSON endpoint

2. **Data Processing**
   - CSV parsing with Pandas
   - API integration with yfinance
   - Regex pattern matching for NLP

3. **UI/UX Design**
   - Responsive web design
   - Modern fintech aesthetics
   - Interactive animations

4. **Software Architecture**
   - MVC pattern (Django)
   - Separation of concerns
   - Modular code organization

## 📝 Future Enhancements

- User authentication and chat history storage
- Real-time stock price updates (WebSockets)
- Charts and visualizations (Chart.js)
- Individual NEPSE stock support
- Portfolio tracking features
- Mobile app version (React Native)

## 👨‍💻 Author

Built as an undergraduate Computer Science project demonstrating:
- Django web framework
- API integration
- Full-stack development
- Financial technology concepts

## 📄 License

This is an educational project. Feel free to use and modify for learning purposes.

---

**Need Help?** Check the [Django documentation](https://docs.djangoproject.com/) or search Stack Overflow for common Django issues.
