alphabets = [
    "a","b","c","d","e","f","g","h","i","j","k","l","m",
    "n","o","p","q","r","s","t","u","v","w","x","y","z"
]

def Caesar_cipher (plan_text, shift_key,dirction):
    if dirction == "encrypt":
        cipher_text =""
        for char in plan_text:
            if char in alphabets:
                position =  alphabets.index(char)
                new_postion = (position + shift_key)%26
                cipher_text += alphabets[new_postion]
            else:
                cipher_text += char
        print(f"after encryption your message is : {cipher_text}")
    elif dirction == "decrypt":
        user_plane_text =""
        for char in plan_text:
            if char in alphabets:
                position =  alphabets.index(char)
                new_postion = (position - shift_key)%26
                user_plane_text += alphabets[new_postion]
            else:
                user_plane_text += char
        print(f"after decryption your message is : {user_plane_text}")
    else:
        print("Invalid input please try again ! ")


end = False
while not end:

    what_to_do =input("Enter (encrypt) for encryption & (decrypt) for decryption \n").lower()
    write_msg = input("enter your massege \n").lower()
    shift = int(input("enter shift key\n"))
    Caesar_cipher (plan_text= write_msg, shift_key= shift, dirction = what_to_do)

    user_want = input("Enter (yes) to continue or (no) to stop : ")
    if user_want =="no" or user_want =="No":
        end = True

        print("thank you... Good bye!!!!!!")
    elif user_want == "Yes" or user_want == "yes":
        end= False

    else:
        print("Invalid input please try again ! ")