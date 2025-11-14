# Hey, Welcome to the Password Strength Checker!
# This script checks the strength of a given password based on various criteria.

Check_Password_Strength = input("Enter your password to check its strength: ")
strength = 0

# Check for length
if len(Check_Password_Strength) >= 8:
    strength += 1
    if len(Check_Password_Strength) >= 12:
        strength += 1
#Check for uppercase letters 
for char in Check_Password_Strength:
    if char.isupper():
        strength += 1
        break
#Check for lowercase letters 
for char in Check_Password_Strength:
    if char.islower():
        strength += 1
        break
#Check for a Special Char -- Using ASCII ((48 <= ord(char) <= 57) or (65 <= ord(char) <= 90) or (97 <= ord(char) <= 122)))
for char in Check_Password_Strength:
    if not char.isalnum():    
        strength += 1
        break 
#Check for digits 
for char in Check_Password_Strength:
    if 48 <= ord(char) <= 57:
        strength += 1
        break 
    

if strength >= 5:
    print(f'{Check_Password_Strength}: Your Password is Great')
elif strength == 3 or strength == 4:
    print(f'{Check_Password_Strength}: Your Password Strength is medium')
else:
    print(f'{Check_Password_Strength}: Your Password Strength is Poor')