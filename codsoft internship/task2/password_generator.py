import random
char = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()"
length = int(input("Enter required password length: ")) #Asks user for password length
password = ""
for i in range(length):
    password += random.choice(char)
print("Your Generated Password is:", password) #generates a random password based on given length.
