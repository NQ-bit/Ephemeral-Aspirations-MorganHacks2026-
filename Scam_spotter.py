import random
import time

# ---------------------------------------------------------
# COLOR CODES
# ---------------------------------------------------------
RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"

# ---------------------------------------------------------
# SCENARIOS: EMAILS + VOICE CALLS
# ---------------------------------------------------------
scenarios = [
    # Scam Emails
    {
        "type": "email",
        "sender": "support@fakeuniversity.edu.phish.biz",
        "subject": "URGENT: Your student account will be suspended",
        "body": "Please verify your account immediately.",
        "correct": "scam",
        "reason": [
            "The domain ends in .biz — universities do NOT use this.",
            "Scammers use URGENT threats to scare you.",
            "Real schools never suspend accounts through random emails."
        ]
    },
    {
        "type": "email",
        "sender": "offers@cheapcrypto.io",
        "subject": "Claim your prize now",
        "body": "You are a winner! Claim your prize today.",
        "correct": "scam",
        "reason": [
            "Prize scams often say you 'won' something you never entered.",
            "Crypto domains like .io are commonly used in scams.",
            "High-pressure language like 'claim now' is a red flag."
        ]
    },
    {
        "type": "email",
        "sender": "itdesk@university.edu",
        "subject": "Action required",
        "body": "Click here to verify: http://185.234.12.99/login",
        "correct": "scam",
        "reason": [
            "IP address login links are almost always phishing.",
            "Real universities use official .edu login pages.",
            "Scammers try to steal passwords using fake login pages."
        ]
    },

    # Safe Emails
    {
        "type": "email",
        "sender": "alex@gmail.com",
        "subject": "Meeting tomorrow",
        "body": "Here’s the schedule.\n\nRegards,\nAlex",
        "correct": "safe",
        "reason": [
            "Normal sender address.",
            "No threats, no pressure, no links.",
            "Has a natural, friendly signature."
        ]
    },
    {
        "type": "email",
        "sender": "teacher@school.edu",
        "subject": "Homework reminder",
        "body": "Don't forget your assignment is due Friday.",
        "correct": "safe",
        "reason": [
            "Legitimate .edu domain.",
            "Normal school communication.",
            "No suspicious links or requests."
        ]
    },

    # Scam Calls
    {
        "type": "call",
        "caller": "Unknown Number",
        "message": "This is the IRS. You owe money. Pay now or face arrest.",
        "correct": "scam",
        "reason": [
            "Government agencies do NOT threaten arrest by phone.",
            "Scammers use fear to force quick decisions.",
            "No real agency demands immediate payment."
        ]
    },
    {
        "type": "call",
        "caller": "Bank Security",
        "message": "Your account is locked. Tell me your PIN to unlock it.",
        "correct": "scam",
        "reason": [
            "Banks NEVER ask for PINs over the phone.",
            "Scammers impersonate banks to steal information.",
            "Pressure + personal info request = scam."
        ]
    },

    # Safe Calls
    {
        "type": "call",
        "caller": "Grandma",
        "message": "Hi honey, just checking in. Love you.",
        "correct": "safe",
        "reason": [
            "Normal family call.",
            "No threats, no money requests.",
            "Friendly tone."
        ]
    },
    {
        "type": "call",
        "caller": "Doctor's Office",
        "message": "Reminder: Your appointment is tomorrow at 3 PM.",
        "correct": "safe",
        "reason": [
            "Legitimate appointment reminder.",
            "No personal info request.",
            "No pressure or threats."
        ]
    }
]

# ---------------------------------------------------------
# VISUALS
# ---------------------------------------------------------
def banner(text):
    print("\n" + MAGENTA + "=" * 60 + RESET)
    print(MAGENTA + text.center(60) + RESET)
    print(MAGENTA + "=" * 60 + RESET)

def email_box(sender, subject, body):
    print("\n" + CYAN + "-" * 60 + RESET)
    print(f"📧 {CYAN}EMAIL FROM:{RESET} {sender}")
    print(f"📌 {CYAN}SUBJECT:{RESET} {subject}")
    print(CYAN + "-" * 60 + RESET)
    print(body)
    print(CYAN + "-" * 60 + RESET)

def call_box(caller, message):
    print("\n" + CYAN + "-" * 60 + RESET)
    print(f"📞 {CYAN}CALL FROM:{RESET} {caller}")
    print(CYAN + "-" * 60 + RESET)
    print(message)
    print(CYAN + "-" * 60 + RESET)

# ---------------------------------------------------------
# EXPLANATION
# ---------------------------------------------------------
def explain_reasons(reason_list):
    print(YELLOW + "\n💡 Here's what you should notice:" + RESET)
    for r in reason_list:
        print(f"   • {r}")

# ---------------------------------------------------------
# SCAM RADAR FOR TEXT (VOICE TRANSCRIPTS, MESSAGES, ETC.)
# ---------------------------------------------------------
def scam_radar(text):
    score = 0
    red_flags = [
        "money", "urgent", "pay", "gift card", "arrest", "virus",
        "remote access", "click", "verify", "pin", "password",
        "bank", "account locked", "winner", "prize"
    ]
    for flag in red_flags:
        if flag in text.lower():
            score += 1
    return score

# ---------------------------------------------------------
# VOICE TRANSCRIPT ANALYZER
# ---------------------------------------------------------
def voice_analyzer():
    banner("VOICE TRANSCRIPT ANALYZER")
    print("Type what the caller said (or paste a transcript).")
    print("This does NOT record audio — it just analyzes text.\n")

    user_text = input("Caller said: ")

    radar_score = scam_radar(user_text)

    print(f"\n📡 Scam Radar Score: {radar_score}")

    if radar_score >= 3:
        print(RED + "⚠ This message contains multiple scam red flags." + RESET)
    elif radar_score == 2:
        print(YELLOW + "⚠ This message has some suspicious elements." + RESET)
    else:
        print(GREEN + "✔ This message appears mostly safe." + RESET)

    print(YELLOW + "\nThis tool teaches you how to spot scam patterns in what people say." + RESET)

# ---------------------------------------------------------
# TEST MODE
# ---------------------------------------------------------
def play_round(balance):
    s = random.choice(scenarios)

    # Show scenario
    if s["type"] == "email":
        email_box(s["sender"], s["subject"], s["body"])
    else:
        call_box(s["caller"], s["message"])

    print("\nIs this SAFE or a SCAM?")
    print("1 = SAFE")
    print("2 = SCAM")

    choice = input("Your answer: ").strip()
    mapping = {"1": "safe", "2": "scam"}

    if choice not in mapping:
        print(RED + "Invalid choice — counting as incorrect." + RESET)
        print("\a")  # beep
        explain_reasons(s["reason"])
        return balance - 20

    player_answer = mapping[choice]
    correct_answer = s["correct"]

    if player_answer == correct_answer:
        print(GREEN + "\n✔ Correct! +$10 added to your bank." + RESET)
        print("\a")  # beep
        explain_reasons(s["reason"])
        return balance + 10
    else:
        print(RED + "\n✘ Incorrect! -$20 lost from your bank." + RESET)
        print("\a")  # beep
        print(YELLOW + f"The correct answer was: {correct_answer.upper()}" + RESET)
        explain_reasons(s["reason"])
        return balance - 20

def test_mode():
    banner("TEST MODE — PROTECT YOUR MONEY")
    print("You start with $100 in your bank account.")
    print("Correct answer: +$10")
    print("Wrong answer: -$20\n")

    balance = 100
    rounds = 7

    for i in range(rounds):
        print(f"\n--- ROUND {i+1} of {rounds} ---")
        balance = play_round(balance)
        print(f"💰 {CYAN}Current Balance:{RESET} ${balance}")
        time.sleep(1)

        if balance <= 0:
            print(RED + "\n🛑 Your bank account hit $0! Game over." + RESET)
            break

    banner("FINAL RESULTS")
    print(f"Your final balance: ${balance}")

# ---------------------------------------------------------
# TRAINING MODE
# ---------------------------------------------------------
def training_mode():
    banner("TRAINING MODE — LEARN THE SIGNS")
    print("You’ll see examples of safe and scam messages.\n")

    for s in scenarios:
        if s["type"] == "email":
            email_box(s["sender"], s["subject"], s["body"])
        else:
            call_box(s["caller"], s["message"])

        input("\nPress ENTER to reveal classification...")
        print(GREEN + f"\n🧠 Correct Classification: {s['correct'].upper()}" + RESET)
        explain_reasons(s["reason"])
        print("\n" + CYAN + "-" * 60 + RESET)
        time.sleep(1)

# ---------------------------------------------------------
# START MENU
# ---------------------------------------------------------
def start_menu():
    while True:
        banner("🎮 SCAM DEFENDER — COLOR + SOUND EDITION 🎮")
        print("1. Start Training")
        print("2. Start Test")
        print("3. Voice Transcript Analyzer")
        print("4. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            training_mode()
            input("\nPress ENTER to return to menu...")
        elif choice == "2":
            test_mode()
            input("\nPress ENTER to return to menu...")
        elif choice == "3":
            voice_analyzer()
            input("\nPress ENTER to return to menu...")
        elif choice == "4":
            banner("GOODBYE — STAY SAFE OUT THERE!")
            break
        else:
            print(RED + "Invalid choice. Try again." + RESET)

# ---------------------------------------------------------
# MAIN
# ---------------------------------------------------------
if __name__ == "__main__":
    start_menu()
