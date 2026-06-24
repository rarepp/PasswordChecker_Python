### 1

def check_password_strength(template):
    if len(password) < 8:
        return "Weak password"
    if password.isupper() or password.islower():
        return "Weak password"
    if password.isdigit() or password.isalpha():
        return "Weak password"
    return "Strong password"

password = input("Enter your password: ")
print(check_password_strength(password))

