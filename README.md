<div align="center">

# 🌸✨ Rahaf’s Command-Line Tool ✨🌸  
### A tiny pink-powered Python script 💕🐣

</div>

---

## 🎀 What This Tool Does

This adorable little CLI script greets you with a personalized message.  
It’s simple, friendly, and perfect for beginners learning Python arguments!  

✨ **Features**  
- 🌟 Personalized greeting  
- 🎀 Simple & beginner-friendly  
- ⚡ Runs instantly from terminal  
- 🪄 No setup required  

---

## 💻 The Code 

```python
import sys

name = sys.argv[1] if len(sys.argv) > 1 else None

if name:
    print(f"Hi {name}! Welcome to Rahaf’s command-line tool.")
else:
    print("Hello!  This is Rahaf’s command-line tool.")
    print("Run it like this: python hello.py YourName")
