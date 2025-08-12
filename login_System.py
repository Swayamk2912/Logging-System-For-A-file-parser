import json
import hashlib
import getpass
import csv

def load_users(file='users.json'):
    try:
        with open(file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("User file not found.")
        return {}

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def authenticate(username, password, users):
    hashed = hash_password(password)
    return users.get(username) == hashed


def parse_file(file='matches.csv'):
    try:
        with open(file, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("Sorry, file not found.")


def main():
    users = load_users()

    print("====== Login ======")
    username = input("Username: ")
    password = getpass.getpass("Password: ")

    if authenticate(username, password, users):
        print("\nLogin Successful. Parsing file...\n")
        parse_file()
    else:
        print("\nInvalid credentials. Access denied.")


if __name__ == '__main__':
    main()
