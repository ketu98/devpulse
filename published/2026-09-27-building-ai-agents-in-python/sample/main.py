def inspect_log(lines):
    return [line for line in lines if "ERROR" in line]

def agent(goal, logs, max_steps=2):
    # Deterministic policy, not an LLM.
    if goal != "summarize_errors" or max_steps < 2:
        raise ValueError("unsupported task or insufficient budget")
    errors=inspect_log(logs)
    return {"error_count":len(errors),"examples":errors[:2]}

assert agent("summarize_errors",["INFO started","ERROR timeout","INFO done"]) == {"error_count":1,"examples":["ERROR timeout"]}
try: agent("delete_logs",[])
except ValueError: pass
else: raise AssertionError("unsupported goal accepted")
print("PASS: bounded read-only tool workflow")
