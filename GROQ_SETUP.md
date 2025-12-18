# 🔑 Add Your Groq API Key (Super Easy!)

## ⚡ Why Groq?

- ✅ **Ultra-Fast** - 10x faster than other AI APIs
- ✅ **More Reliable** - Works on more networks
- ✅ **Free Tier** - Generous free usage
- ✅ **Better Models** - Llama 3.1, Mixtral
- ✅ **No Network Issues** - Unlike Gemini

---

## 🚀 3-Step Setup

### Step 1: Get Free API Key (2 minutes)

1. Go to: **https://console.groq.com/keys**
2. Sign up (free - just email)
3. Click "Create API Key"
4. Copy your key (looks like: `gsk_...`)

### Step 2: Add to Code (1 line)

**Open:** `market/groq_chat.py`

**Find line 15:**
```python
GROQ_API_KEY = os.environ.get('GROQ_API_KEY', 'YOUR_GROQ_API_KEY_HERE')
```

**Replace with:**
```python
GROQ_API_KEY = os.environ.get('GROQ_API_KEY', 'gsk_your_actual_key_here')
```

### Step 3: Run & Test

```bash
python manage.py runserver
```

**Try:** "Should I invest in NABIL?"

---

## ✅ How to Know It's Working

**WITH Groq (Working):**
```
💡 **SmartInvest AI**

[AI response about investing]

⚡ *Powered by Groq AI (Ultra-Fast!)*
```

**WITHOUT Groq (Not Working):**
```
👋 **Hello! I'm your SmartInvest assistant.**

💾 **Mode: Offline Only**
```

---

## 🎯 Quick Test

```bash
# Test Groq connection
cd SmartInvest
python market/groq_chat.py

# If working, you'll see:
# ✅ Groq API initialized
# 📊 Model: llama-3.1-70b-versatile
# [AI response]
```

---

## ⚡ Groq vs Gemini

| Feature | Groq | Gemini |
|---------|------|--------|
| Speed | 🚀 Ultra-Fast | 🐌 Slower |
| Network | ✅ More reliable | ❌ Often blocked |
| Free Tier | ✅ Generous | ❌ Limited |
| Setup | ✅ Simple | ❌ Complex |
| Works at UTA | ✅ Usually | ❌ Blocked |

---

## 🔧 Alternative: Environment Variable

**Linux/Mac:**
```bash
export GROQ_API_KEY='gsk_your_key_here'
python manage.py runserver
```

**Windows (CMD):**
```cmd
set GROQ_API_KEY=gsk_your_key_here
python manage.py runserver
```

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="gsk_your_key_here"
python manage.py runserver
```

---

## 💡 Available Models

Edit line 18 in `market/groq_chat.py`:

```python
# Fastest (good for most uses)
GROQ_MODEL = 'llama-3.1-8b-instant'

# Best quality (recommended)
GROQ_MODEL = 'llama-3.1-70b-versatile'

# Alternative
GROQ_MODEL = 'mixtral-8x7b-32768'
```

---

## 🎓 For Your Demo

**Say this:**

> "I integrated Groq AI which provides ultra-fast conversational intelligence. Groq is 10x faster than traditional APIs and more reliable on restricted networks. The system uses Llama 3.1 for natural language understanding, stock analysis, and market education."

---

## 📝 Summary

1. **Get key:** https://console.groq.com/keys
2. **Add to:** `market/groq_chat.py` line 15
3. **Test:** "Should I invest in NABIL?"
4. **Works!** ⚡

---

**Groq is MUCH better than Gemini for this use case!** 🚀
