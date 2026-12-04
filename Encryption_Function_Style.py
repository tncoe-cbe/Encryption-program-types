def getMethod():
    while True:
        userChoice = input("Please enter your option e for encrypt and d for decrypt : ").strip().lower()
        if(not((userChoice == 'e') or (userChoice == 'd'))):
            print("Enter the correct option.")
            continue
        break
    return userChoice

def getKey():
    while True:
        try:
            userKey = int(input("Please enter your key -25 to +25 (Except 0) : "))
            if not -25 <= userKey <= 25 or userKey == 0:            
                print("Error: Number must be between -25 to 25 and cannot be 0")
                continue
            break
        except ValueError:
            print("Enter a correct Value.")
    return userKey

def getMessage():
    while True:
        userMessage = input("Kindly enter your message : ")

        if(userMessage.strip() == ""):
            print("Enter a valid message")
            continue
        if len(userMessage) > 1000:
            print("Message cannot exceed 1000 characters.")
            continue
        break
    return userMessage

def do_operation(userMessage, userKey, oper):
    eMessage = ""

    if (oper == "d"):
        userKey = -userKey

    for letter in userMessage:
        current_ascii = ord(letter)
        if 65 <= current_ascii <= 90:
            rolled = ((current_ascii - 65 + userKey) % 26) + 65
            eMessage = eMessage + chr(rolled)
        elif 97 <= current_ascii <= 122:
            rolled = ((current_ascii - 97 + userKey) % 26) + 97
            eMessage = eMessage + chr(rolled)
        else:
           eMessage = eMessage + letter

    return eMessage

def do_encrypt(userMessage, userKey):
    eMessage = do_operation(userMessage, userKey, "e")
    return eMessage

def do_decrypt(userMessage, userKey):
    eMessage = do_operation(userMessage, userKey, "d")
    return eMessage

#Main program starts here
run  = True
while run:
    method = getMethod()
    key = getKey()
    message = getMessage()

    if (method == 'e'):
        newMessage = do_encrypt(message, key)
        print("Encrypted message is : ", newMessage)
    else:
        newMessage = do_decrypt(message, key)
        print("Decrypted message is : ", newMessage)

    while True:
        response = input("Enter x to quit or c to continue: ").strip().lower()
        if response == 'x':
            run = False
            break
        elif response == 'c':
            run = True
            break
        else:
            print("Please enter only x or c.")
            continue