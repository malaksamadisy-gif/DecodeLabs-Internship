import string
import re

score = 0
password= input("Enter your password: ")
if len(password) <= 8 :
    print("password should be more than 8 characters long, because it is exposed to brute force attacks")
    print("password is weak")
else:
    score+=1

    if not re.search(r"[A-Z]", password):
         print("password should contain at least one uppercase letter")
    else:
        score+=1

    if not re.search(r"[a-z]", password):
        print("password should contain at least one lowercase letter")
    else:
        score+=1

    if not re.search(r"\d", password):
        print("password should contain at least one digit")
    else:
        score+=1

    if not any(char in string.punctuation for char in password):
        print("password should contain at least one special character")
    else:
        score += 1

    if score == 5:
        print("password is strong")

    elif score==4:
        print("password is medium")

    else:
        print("password is weak")

