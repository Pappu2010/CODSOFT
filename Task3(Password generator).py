# TASK:3 - PASSWORD GENERATOR
import random, string


def password_generator(length):
    password_characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(password_characters)

    return password


def main():
    print("******** PASSWORD GENERATOR ********")

    while True:
        try:
            length = int(input("Enter password length: "))

            if length <= 0:
                print("Length must be greater than 0")
            else:
                break

        except ValueError:
            print("Please enter a valid number")

    created_password = password_generator(length)

    print("Your Password generated successfully:", created_password)


main()
