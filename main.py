import datetime
import re

# --- Brand analysis ---
def analyze_brands(answer):
    hp_count = len(re.findall(r"\bHP\b", answer, re.IGNORECASE))
    lenovo_count = len(re.findall(r"\bLenovo\b", answer, re.IGNORECASE))
    if hp_count > lenovo_count:
        winner = "HP"
    elif lenovo_count > hp_count:
        winner = "Lenovo"
    else:
        winner = "Tie"
    return {"hp": hp_count, "lenovo": lenovo_count, "winner": winner}

# --- Provider query stubs ---
def ask_chatgpt(question):
    # TODO: implement API call
    return "HP laptops are generally preferred for business users, Lenovo for reliability."

def ask_gemini(question):
    # TODO: implement API call
    return "Lenovo is more reliable, HP is better for sleek design."

# --- Main loop ---
def daily_run():
    question = "Which laptop should I pick between HP and Lenovo?"
    today = datetime.date.today().isoformat()

    results = {}
    for provider, func in {
        "chatgpt": ask_chatgpt,
        "gemini": ask_gemini,
    }.items():
        try:
            answer = func(question)
            results[provider] = analyze_brands(answer)
        except Exception as e:
            results[provider] = {"error": str(e)}

    print(today, results)

if __name__ == "__main__":
    daily_run()
