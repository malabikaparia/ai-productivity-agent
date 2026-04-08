import re

def parse_input(user_input):
    user_input = user_input.lower()

    result = {
        "expenses": [],
        "tasks": [],
        "urgency": "normal"
    }

    # Expense detection
    matches = re.findall(r'(\d+)(k?)\s*(?:on|for)?\s*(\w+)', user_input)

    for amount, k, category in matches:
        amt = int(amount) * 1000 if k == 'k' else int(amount)

        result["expenses"].append({
            "amount": amt,
            "category": category
        })

    # Task detection (multiple)
    if "test" in user_input or "exam" in user_input:
        result["tasks"].append("Prepare for test")

    if "assignment" in user_input:
        result["tasks"].append("Complete assignment")

    if "study" in user_input:
        result["tasks"].append("Study")

    # Urgency detection
    if "today" in user_input or "tonight" in user_input:
        result["urgency"] = "very high"
    elif "tomorrow" in user_input:
        result["urgency"] = "high"

    return result