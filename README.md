  # Python Password Strength Checker

A simple Python program to check the strength of passwords using common password lists and basic strength rules. This tool helps you understand if your password is weak, decent, or strong and provides suggestions for improvement.

## Features

- Checks password length.
- Validates presence of:
  - Lowercase letters
  - Uppercase letters
  - Numbers
  - Special characters
- Detects very common passwords using a CSV file.
- Provides feedback and suggestions to improve password strength.
- Allows checking multiple passwords continuously until the user exits.

## Getting Started

### Prerequisites

- Python 3.x installed on your system.
- `passwords.csv` file containing a list of common passwords (one per line).  
  If the CSV file is missing, the program will use a small default list of common passwords.

### Installation

1. Clone this repository:  
   `git clone https://github.com/yourusername/password-checker.git`

2. Navigate to the project directory:  
   `cd password-checker`

3. Make sure you have a CSV file with common passwords in the project folder or rely on the default list.

## Usage

1. Run the script:  
   `python password_checker.py`

2. Enter a password when prompted.

3. The program will print:
   - Password strength (Weak, Decent, Strong)
   - Suggestions to improve the password

4. You can check multiple passwords until you choose to exit.

## Example

Enter a password to check: `P@ssw0rd`

--- Password Check Result ---
Decent password, but could be stronger.

Suggestions to improve your password:
Add lowercase letters.
Add special characters.


## How It Works

### Load Common Passwords
The script reads passwords from a CSV file. If the file is missing, it defaults to a small built-in list.

### Password Scoring
Each password is scored based on:
- Length (≥12 = 2 points, ≥8 = 1 point)
- Presence of lowercase letters, uppercase letters, numbers, and special characters (1 point each)  

If the password is found in the common passwords list, the score is automatically set to 0.

### Feedback
The program provides suggestions to improve weak passwords.

## Customization

- Update the `specialChars` variable in the script to modify what characters count as "special."
- Replace `passwords.csv` with your own list of common passwords to strengthen security.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments

- Inspired by general password security best practices.
- Uses a CSV file to efficiently check for common passwords.
