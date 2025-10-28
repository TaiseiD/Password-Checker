import csv

def loadCommonPasswords(csvFile):
    commonPasswords = []

    try:
        file = open(csvFile, newline='', encoding='utf-8')
        reader = csv.reader(file)
        for row in reader:
            if row:
                commonPasswords.append(row[0].strip().lower())
        file.close()
    except FileNotFoundError:
        print(f"CSV file '{csvFile}' not found. Using a small default list.")
        commonPasswords = ['123456', 'password', 'qwerty', 'abc123', '111111', 'admin']

    return commonPasswords

def checkPasswordStrength(password, commonPasswords):
    score = 0
    feedback = []

    # LENGTH
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Too short (min 8 chars).")

    # CHAR TYPES
    hasLowercase = any(c.islower() for c in password)
    if hasLowercase:
        score += 1
    else:
        feedback.append("Add lowercase letters.")


    hasUppercase = any(c.isupper() for c in password)
    if hasUppercase:
        score += 1
    else:
        feedback.append("Add uppercase letters.")


    hasNumber = any(c.isdigit() for c in password)
    if hasNumber:
        score += 1
    else:
        feedback.append("Add numbers.")


    specialChars = "! @ # $ % ^ & * ( ) - _ = + [ ]  { } | ; : ' , . < > ? / ` ~"
    hasSpecial = any(c in specialChars for c in password)
    if hasSpecial:
        score += 1
    else:
        feedback.append("Add special characters.")


    #CHECKER IN CSV
    if password.lower() in commonPasswords:
        feedback.append("Very common password. Choose something unique.")
        score = 0

    print("\n--- Password Check Result ---")

    if score >= 6:
        print("Strong password!")
    elif score >= 4:
        print("Decent password, but could be stronger.")
    else:
        print("Weak password!")

    if feedback: 
        print("\nSuggestions to improve your password:")
        for message in feedback:
            print(message)

#MAIN
commonPasswords = loadCommonPasswords("passwords.csv")

while True:
    passkey = input("\nEnter a password to check: ")
    checkPasswordStrength(passkey, commonPasswords)

    userChoice = input("\nDo you want to check another password? (yes/no): ").lower()

    if userChoice == 'no' :
        print("Goodbye!")
        break