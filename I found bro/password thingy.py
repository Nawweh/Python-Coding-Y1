import string
import randomword
import random

char_list = string.ascii_lowercase
num_list = string.digits
spec_list = string.punctuation

def menu():
    valid = False

    while valid == False:
        print('''PASSWORD THINGY MENU
=====================================        
1: check password effectiveness
2: generate secure password''')

        try:
            option = int(input())

            if option > 0 and option < 3:
                valid = True
                return option

            else:
                print("Please input either 1 or 2")

        except:
            print("Please input a number")

def check_password():

    count = 0
    score = 0

    is_lower = False
    is_upper = False
    is_num = False
    is_spec = False
    is_rep = False
    is_len = False

    print('''CHECK PASSWORD
===================
INPUT PASSWORD:''')

    password = input()

    for character in password:

        for char in char_list:
            if character == char:
                is_lower = True

            if character == char.upper():
                is_upper = True

        for num in num_list:
            if character == num:
                is_num = True

        for spec in spec_list:
            if character == spec:
                is_spec = True


    for i in range(len(password)):
        if len(password)-3 >= i:
            if password[i] == password[i+1] and password[i+1] == password[i+2]:
                is_rep = True
                score -=3

            if password[i].lower() == "q" and password[i+1].lower() == "w" and password[i+2].lower() == "e":
                is_rep = True
                score -=2

            if ord(password[i])+1 == ord(password[i+1]) and ord(password[i+1])+1 == ord(password[i+2]):
                 is_rep = True
                 score -=2

            if ord(password[i])-1 == ord(password[i+1]) and ord(password[i+1])-1 == ord(password[i+2]):
                is_rep = True
                score -=2

    if len(password) >= 12:
        is_len = True
        score +=3

    if is_lower == True:
        score +=1

    if is_upper == True:
        score +=1

    if is_num == True:
        score +=1

    if is_spec == True:
        score +=2

    if score < 0:
        score = 0

    print(f'''              SCORE BREAKDOWN
=============================================
repeating or predictable characters: {is_rep}
length above 11 characters: {is_len}
contains lowercase character: {is_lower}
contains uppercase character: {is_upper}
contains a number: {is_num}
contains a special character: {is_spec}
Final Score: {score}
''')

    if score == 0:
        print("OVERALL RANK: F")

    elif score == 1:
        print("OVERALL RANK: E")

    elif score == 2:
        print("OVERALL RANK: D")

    elif score == 3:
        print("OVERALL RANK: C")

    elif score >=4 and score <= 5:
        print("OVERALL RANK: B")

    elif score >=6 and score <= 7:
        print("OVERALL RANK: A")

    elif score >= 8:
        print("OVERALL RANK: S")


def gen_password():
    count = 0
    gen_pass = ""

    ran_upper = random.randint(0 , 2)

    while count <= 2:
        ran_word = randomword.get_random_word()
        print(ran_word)

        if len(ran_word) >= 5 and len(ran_word) <= 10:
            if count == ran_upper:
                ran_word = ran_word.upper()

            gen_pass = gen_pass + ran_word + "."
            count+=1

    random_num = str(random.randint(1000 , 9999))
    gen_pass = gen_pass + random_num

    print(f"your password is: {gen_pass}")


def main():
    option = menu()

    if option == 1:
        check_password()

    elif option == 2:
        gen_password()

main()