from collections import Counter
from math import sqrt

def vector(text):
    return Counter(text.lower().split())

def cosine(a,b):
    numerator=sum(v*b.get(k,0) for k,v in a.items())
    denominator=sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
    return numerator/denominator if denominator else 0.0

q=vector("python web api")
docs=["python api framework","banana yellow fruit","web api service"]
ranked=sorted(docs,key=lambda d:cosine(q,vector(d)),reverse=True)
assert ranked[-1]=="banana yellow fruit" and cosine(q,q)==1.0
assert cosine(q,vector(""))==0.0
print(ranked)
