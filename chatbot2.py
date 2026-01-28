def daily():
    if user_input=='hello':
        print("Hi!")
    elif user_input=='hi':
        print("Hello!")
    elif user_input=='how are you':
        print("i am fine,and you")
    elif user_input=='i am fine':
        print("That's great!  how may i help you")
    elif user_input=='fine':
        print("That's great!  how may i help you")
    elif user_input=='good':
        print("That's great!  how may i help you")
    elif user_input=='well':
        print("That's great!  how may i help you")
    elif user_input=='all good':
        print("That's great!  how may i help you")
    elif user_input=="what is your name":
        print("I am a normal Chatbot")
    elif user_input=='what are you doing':
        print("i am talking to you")
    elif user_input=='bye':
        print("bye bye! take care")
    else:
        print("sorry i can not understand")
    
    
    
while True:
    user_input=input().lower()
    daily()
