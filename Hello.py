import sys

name = sys.argv[1] if len(sys.argv) > 1 else None

if name:
    print(f"Hi {name}! Welcome to Rahaf’s command-line tool.")
else:
    print("Hello!  This is Rahaf’s command-line tool.")
    print("Run it like this: python hello.py YourName")
