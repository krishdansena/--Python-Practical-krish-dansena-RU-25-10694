
# Name: Krish Dansena
# ERP ID: RU-25-10694
# Unit: 1
# Question Number: Q1.2
# Program: Text Forensics & Password Policy Auditor

import re
import string

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

# Word and sentence count
words = paragraph.split()
sentences = re.split(r'[.!?]+', paragraph)
sentences = [s for s in sentences if s.strip()]

print("\n========== TEXT FORENSICS REPORT ==========")

print("Total Words:", len(words))
print("Total Sentences:", len(sentences))
print("Total Characters:", len(paragraph))

# Character breakdown
uppercase = sum(1 for ch in paragraph if ch.isupper())
lowercase = sum(1 for ch in paragraph if ch.islower())
digits = sum(1 for ch in paragraph if ch.isdigit())
spaces = sum(1 for ch in paragraph if ch.isspace())
special = sum(1 for ch in paragraph
              if not ch.isalnum() and not ch.isspace())

print("\nCharacter Breakdown:")
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
palindromes = []

for word in words:
    clean = word.strip(string.punctuation).lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)

print("\nPalindrome Words:", palindromes)

# Reverse words
reversed_words = [word[::-1] for word in words]
print("Reversed Words:", reversed_words)

# Mask email and phone numbers
def mask_email(text):
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

    def replace(match):
        email = match.group()
        name, domain = email.split("@", 1)
        return name[:2] + "***@" + domain

    return re.sub(pattern, replace, text)


def mask_phone(text):
    return re.sub(
        r'\b\d{10}\b',
        lambda m: "******" + m.group()[-4:],
        text
    )


masked_text = mask_email(paragraph)
masked_text = mask_phone(masked_text)

print("\nMasked Preview:")
print(masked_text)

# Password strength checker
print("\n========== PASSWORD SECURITY REPORT ==========")

rules = [
    (len(password) >= 10, "Length at least 10 characters"),
    (any(c.islower() for c in password) and
     any(c.isupper() for c in password), "Mixed uppercase and lowercase"),
    (any(c.isdigit() for c in password), "Contains a digit"),
    (any(not c.isalnum() and not c.isspace()
         for c in password), "Contains a special symbol"),
    (not any(c.isspace() for c in password), "No spaces")
]

score = 0

for passed, description in rules:
    if passed:
        score += 1
        print("[PASS]", description)
    else:
        print("[FAIL]", description)

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")

print("\n========== END OF REPORT ==========")
