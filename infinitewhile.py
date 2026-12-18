
while True:
    message = input("You: ").lower()

    if message == "bye":
        print("Bot: Bye!")
        break

    elif message == "library":
        print("Bot: The library is open from 8:30 AM to 6 PM, Monday to Saturday.")

    elif message == "bus":
        print("Bot: Apply for a bus pass at the transport office.")

    else:
        print("Bot: I do not know. Please contact the office.")
