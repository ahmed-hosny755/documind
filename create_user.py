from getpass import getpass

from src.auth import create_user, init_auth

init_auth()
username = input("Username: ").strip()
role = input("Role (admin/employee): ").strip()
create_user(username, getpass("Password: "), role)
print("User created.")