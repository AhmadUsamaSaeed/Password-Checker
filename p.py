# 🔑 Password Strength Checker

user_password = input("Enter your password: ")

# Initialize strength conditions
has_upper = False
has_lower = False
has_digit = False
has_symbol = False

# Loop through each character
for char in user_password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_digit = True
    elif not char.isalnum():
        has_symbol = True

# Check password strength
if len(user_password) < 8:
    print("❌ Weak password — must be at least 8 characters long.")
elif has_upper and has_lower and has_digit and has_symbol:
    print("✅ Strong password!")
elif (has_upper or has_lower) and (has_digit or has_symbol):
    print("🟡 Medium strength password.")
else:
    print("❌ Weak password.")
