from fastapi import FastAPI
from fastapi.testclient import TestClient

app=FastAPI()
DOCS={"d1":"Python supports FastAPI web services","d2":"RAG retrieves relevant documents","d3":"Bananas are fruit"}

def retrieve(query):
    words=set(query.lower().split())
    scored=[(len(words & set(content.lower().split())),doc,content) for doc,content in DOCS.items()]
    return [(doc,content) for score,doc,content in sorted(scored,reverse=True)[:2] if score]

@app.get("/query")
def query(q:str):
    found=retrieve(q)
    # Mock extractive generator: no unsupported answer when no evidence.
    return {"answer":" ".join(text for _,text in found) if found else "No evidence found","sources":[doc for doc,_ in found]}

if __name__=="__main__":
    with TestClient(app) as client:
        r=client.get("/query",params={"q":"FastAPI"}).json()
        assert r["sources"]==["d1"] and "FastAPI" in r["answer"]
        assert client.get("/query",params={"q":"unknown"}).json()["sources"]==[]
    print("PASS: retrieval, grounded mock answer, no-evidence case")
