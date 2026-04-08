def suggest_next(data):
    tasks = data.get("tasks", [])
    expenses = data.get("expenses", [])

    # Urgent tasks first
    urgent_tasks = [t for t in tasks if t["urgency"] in ["very high", "high"]]

    if urgent_tasks:
        task = urgent_tasks[-1]["task"]
        return f"⚠️ Do this now: {task} (deadline near)"

    if tasks:
        return f"Next task: {tasks[-1]['task']}"

    if expenses:
        total = sum(e["amount"] for e in expenses)

        if total > 2000:
            return f"💸 Total spending ₹{total}. Consider reducing expenses."

        return f"₹{total} spent. You're within control."

    return "✅ No pending actions. You're on track."