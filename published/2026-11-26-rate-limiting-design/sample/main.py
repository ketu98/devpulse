from threading import Lock
from time import monotonic
from collections import deque

class Limiter:
    def __init__(self, limit, window, clock=monotonic):
        if limit < 1 or window <= 0:
            raise ValueError("invalid policy")
        self.limit, self.window, self.clock = limit, window, clock
        self.events, self.lock = {}, Lock()
    def allow(self, key):
        with self.lock:
            now = self.clock()
            q = self.events.setdefault(key, deque())
            while q and q[0] <= now - self.window:
                q.popleft()
            if len(q) >= self.limit:
                return False
            q.append(now)
            return True

now = [0]
r = Limiter(2, 10, lambda: now[0])
assert r.allow("a") and r.allow("a") and not r.allow("a")
assert r.allow("b")
now[0] = 9
assert not r.allow("a")
now[0] = 10
assert r.allow("a")
print("PASS: exact sliding window and independent keys")
