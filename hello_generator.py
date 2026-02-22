import random

messeges = [ 
    "hello world",
     "Hello, World!",
    "HELLO, WORLD!",
    "hello, world!",
    "Hello Python World!",
    "👋 Hello, World!"
    
]

print ("=== hello world generator ===")

while True:
    user_input = input("Press Enter to generate a message or 'q' to quit: ")
    if user_input.lower() == 'q':
        break
    print(random.choice(messeges))

    