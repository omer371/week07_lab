import bcrypt
import os
import re

USER_FILE = "users.txt"


def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())


def verify_password(password, hashed):
    return bcrypt.checkpw(password.encode(), hashed)


def user_exists(username):
    if not os.path.exists(USER_FILE):
        return False
    with open(USER_FILE, "r") as f:
        for line in f:
            if line.split(",")[0] == username:
                return True
    return False


def register_user():
    """Registers a new user with hashed password."""
    username = input("Enter username: ")

    if user_exists(username):
        print("Username already exists. Try another one.")
        return

    password = input("Enter password: ")
    confirm = input("Confirm password: ")

    if password != confirm:
        print("Passwords do not match!")
        return

    # Simple password validation
    if len(password) < 6 or not re.search(r"\d", password):
        print("Password must be at least 6 characters and contain a number.")
        return

    hashed = hash_password(password)

    with open(USER_FILE, "a") as f:
        f.write(f"{username},{hashed.decode()}\n")

    print("Registration successful!")


def login_user():
    """Logs in a registered user."""
    username = input("Enter username: ")
    password = input("Enter password: ")

    if not os.path.exists(USER_FILE):
        print("No users registered yet.")
        return

    with open(USER_FILE, "r") as f:
        for line in f:
            saved_user, saved_hash = line.strip().split(",", 1)
            if saved_user == username:
                if verify_password(password, saved_hash.encode()):
                    print(f"Welcome, {username}!")
                    return
                else:
                    print("Incorrect password.")
                    return
    print("Username not found.")


def main():
    while True:
        print("\n--- Authentication System ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
