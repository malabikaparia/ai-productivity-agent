from agent.agent import run_agent
from session import create_session, list_sessions, load_session, delete_session

print("=== AI Productivity Agent ===")

while True:
    print("\nChoose an option:")
    print("1. Start new session")
    print("2. Load previous session")
    print("3. Delete session")
    print("4. Exit")

    choice = input("Enter choice: ")
    
    if choice == "1":
        session_file = create_session()
        print(f"\n🧠 New session: {session_file}")
        break

    elif choice == "2":
        sessions = list_sessions()
        if sessions:
            idx = int(input("Select session number: "))
            session_file = load_session(idx)
            if session_file:
                print(f"\n📂 Loaded: {session_file}")
                break

    elif choice == "3":
        sessions = list_sessions()
        if sessions:
            idx = int(input("Select session to delete: "))
            delete_session(idx)

    elif choice == "4":
        print("Goodbye!")
        exit()

    else:
        print("Invalid choice.")

while True:
    user_input = input("\nEnter input: ")

    if user_input.lower() == "exit":
        print("Session ended. Goodbye!")
        break

    result = run_agent(user_input, session_file)
    parsed = result["parsed"]
    data = result["data"]

    print("\n--- Agent Output ---")

    # Expenses
    if parsed["expenses"]:
        print("💰 Expenses logged:")
        for e in parsed["expenses"]:
            print(f"  - ₹{e['amount']} ({e['category']})")

        total_input = sum(e["amount"] for e in parsed["expenses"])
        print(f"\n💵 Total spent (this entry): ₹{total_input}")

    # Category totals
    if data["expenses"]:
        category_totals = {}

        for e in data["expenses"]:
            cat = e["category"]
            category_totals[cat] = category_totals.get(cat, 0) + e["amount"]

        print("\n📊 Session Category Spending:")
        for cat, amt in category_totals.items():
            print(f"  - {cat.capitalize()}: ₹{amt}")

    # Tasks
    if parsed["tasks"]:
        print("\n📝 Tasks added:")
        for t in parsed["tasks"]:
            print(f"  - {t}")

    print("\n🤖 Suggestion:")
    print(result["decision"])