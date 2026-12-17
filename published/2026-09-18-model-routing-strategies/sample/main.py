def route(task, text, available):
    preferred = "heavy" if task=="reasoning" or len(text)>100 else "light"
    if preferred in available: return preferred
    fallback = "light" if preferred=="heavy" else "heavy"
    if fallback in available: return fallback
    raise RuntimeError("no eligible model")

assert route("classification","hello",{"light","heavy"})=="light"
assert route("reasoning","short",{"light","heavy"})=="heavy"
assert route("classification","hello",{"heavy"})=="heavy"
try: route("reasoning","short",set())
except RuntimeError: pass
else: raise AssertionError("invented availability")
print("PASS: task routing, fallback, no eligible models")
