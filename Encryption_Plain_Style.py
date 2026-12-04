while (True):
    operation = input("Enter the character e for encryption and d for decryption or x to exit :")

    if(operation.lower() == 'x'):
        print("See you until next time.")
        break
    elif(not((operation.lower() == 'e') or (operation.lower() == 'd'))):
        print("Enter the correct option.")
        continue
    else:
        while(True):
            try:
                position = int(input("Enter the number between -25 to 25 (Except 0) :"))
                if(position == 0 or not(-25 <= position <= 25)):
                    print("Error: Number must be between -25 to 25 and cannot be 0")
                    continue
                break
            except ValueError:
                print("Enter the valid number given in that range.")

        message = input("Enter the message to be encrypted or decrypted :")
        if (message != ""):
            if(operation.lower() == 'd'):
                position = -position

            print("Result: ", end="")
            for letter in message:
                current_ascii = ord(letter)
                
                if 65 <= current_ascii <= 90:
                    rolled = ((current_ascii - 65 + position) % 26) + 65
                    print(chr(rolled),end="")
                elif 97 <= current_ascii <= 122:
                    rolled = ((current_ascii - 97 + position) % 26) + 97
                    print(chr(rolled),end="")
                else:
                    print(letter, end="")
        print("\n")
