print("\n\n\nMsg Completer!\n\n\n")

while True:
    msg_topic = input("(1. To ask to go somewhere, 2. To ask their health, 3. Birthday wish, 4. Happy wishes)\n"
                      "\nEnter the msg topic: ")

    if '1' in msg_topic or 'somewhere' in msg_topic or 'go' in msg_topic:
        name = input('\nEnter The name of the person to whom you wanna send msg: ')
        place = input("Enter the place name: ")
        print(f"Your Msg: Hi {name}! Can we meet today at {place}.")

    elif '2' in msg_topic or 'health' in msg_topic:
        name = input('\nEnter The name of the person to whom you wanna send msg: ')
        print(f"\nYour Msg: Hi {name}! I heard that you have been very ill these days. Get well soon!")

    elif '3' in msg_topic or 'birthday' in msg_topic:
        name = input('\nEnter The name of the person to whom you wanna send msg: ')
        print(f"\nYour Msg: Hi {name}! Happy birthday to you! Hoping your day is as special as you are!")

    elif '4' in msg_topic or 'best' in msg_topic or 'wishes' in msg_topic:
        name = input('\nEnter The name of the person to whom you wanna send msg: ')
        wish_name = input("\nEnter the wish name (Eg: happy diwali): ")
        print(f"\nYour Msg: Hi {name}! I have written this message to wish you '{wish_name}'")
