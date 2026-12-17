def fit(system, turns, current, budget, count):
    # count must implement the provider's full message accounting in production
    chosen = [system, *[m for turn in turns for m in turn], current]
    if count([system,current]) > budget:
        raise ValueError("mandatory messages exceed budget")
    remaining = list(turns)
    while count(chosen) > budget:
        remaining.pop(0)
        chosen = [system, *[m for turn in remaining for m in turn], current]
    return chosen

system=("system","policy")
current=("user","new question")
turns=[(("user","old question"),("assistant","old answer")), (("user","recent"),("assistant","reply"))]
# Explicit word-count proxy for a deterministic demonstration, NOT tokenizer output.
count=lambda messages: sum(len(text.split())+1 for _,text in messages)
result=fit(system,turns,current,9,count)
assert result == [system,*turns[1],current]
assert len(turns)==2
try:
    fit(system,turns,current,1,count)
except ValueError:
    pass
else:
    raise AssertionError("mandatory content silently lost")
print("PASS: preserve policy and current question; trim whole turns")
