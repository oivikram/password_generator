# plan
# step1:
# create all variable for letters, numbers and special characters
# step 2:
# create a variable for pasword as list
# step 3:
# ask user for password length and store it in a variable
# step4:
# for loop use with random.choice function
# step 5:
# use random.shuffle 

import random

letters = [
'a','b','c','d','e','f','g','h','i','j','k','l','m',
'n','o','p','q','r','s','t','u','v','w','x','y','z',
'A','B','C','D','E','F','G','H','I','J','K','L','M',
'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
]

numbers = ['0','1','2','3','4','5','6','7','8','9']

special_characters = [
'!','@','#','$','&','*']
user_letter = int(input("provide how many letter you want in password\n "))
user_numbers = int(input("provide how many letter you want in password\n "))
user_symbol = int(input("provide how many letter you want in password\n "))

password_list = []

for i in range(1,user_letter+1):
    char = random.choice(letters)
    password_list += char
# print(password_list)

for i in range(1,user_numbers+1):
    char = random.choice(numbers)
    password_list += char
# print(password_list)

for i in range(1,user_symbol+1):
    char = random.choice(special_characters)
    password_list += char
# print(password_list)

random.shuffle(password_list)
# print(password_list)

password=""
for i in password_list:
    password += i
print(password)