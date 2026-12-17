import json
import hashlib
from time import monotonic

class Cache:
    def __init__(self, ttl, clock=monotonic):
        self.ttl,self.clock,self.values = ttl,clock,{}
    def ask(self, tenant, model, prompt, parameters, generate):
        key = hashlib.sha256(json.dumps([tenant,model,prompt,parameters], sort_keys=True).encode()).hexdigest()
        now = self.clock()
        if key in self.values and self.values[key][0] > now:
            return self.values[key][1]
        response = generate(prompt)
        self.values[key] = (self.clock()+self.ttl,response)
        return response

now = [0]
calls = []
def mock(prompt):
    calls.append(prompt)
    return "mock:" + prompt

cache = Cache(5,lambda: now[0])
assert cache.ask("a","v1","hello",{},mock) == cache.ask("a","v1","hello",{},mock)
assert len(calls) == 1
cache.ask("b","v1","hello",{},mock)
cache.ask("a","v2","hello",{},mock)
now[0] = 5
cache.ask("a","v1","hello",{},mock)
assert len(calls) == 4
print("PASS: cache hit, tenant/model separation, expiration")
