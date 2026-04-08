from agent.parser import parse_input
from agent.actions import log_expense, create_task, load_data
from agent.decision import suggest_next
from agent.actions import set_data_file

def run_agent(user_input, session_file):
    set_data_file(session_file)

    parsed = parse_input(user_input)

    if parsed["expenses"]:
        log_expense(parsed["expenses"])

    for task in parsed["tasks"]:
        create_task(task, parsed["urgency"])

    data = load_data()
    decision = suggest_next(data)

    return {
        "parsed": parsed,
        "decision": decision,
        "data": data
    }