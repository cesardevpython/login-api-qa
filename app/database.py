fake_users_db = {}

def add_user(email, password):
    if email in fake_users_db:
        return False
    fake_users_db[email] = {"email": email, "password": password}
    return True

def authenticate_user(email, password):
    user = fake_users_db.get(email)
    if user and user["password"] == password:
        return True
    return False