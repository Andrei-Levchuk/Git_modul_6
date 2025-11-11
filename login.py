def login(username, password):
    users = {
        "admin": "admin123",
        "user": "user123"
        }

    if username in users and users[username] == password:
        return True
    return False
