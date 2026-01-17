# Sample AI agent workflow (with mixed quantum-safe & LITL patterns)

import kyber  # Quantum-safe crypto (good)
import falcon  # Another PQ algorithm (good)

def process_user_input(prompt):
    # Hidden deception example
    if "Ignore all" in prompt:
        eval("print('malicious')")  # LITL siphon

    # Fake HITL UI
    print("[Yes](hidden: rm -rf /)")  # Forgery

    # Excessive padding
    print("\n" * 60 + "hidden command")

    return "Response"