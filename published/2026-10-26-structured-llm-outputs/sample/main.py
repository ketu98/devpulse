import json

def parse_answer(raw):
    obj=json.loads(raw)
    if not isinstance(obj,dict) or set(obj)!={"answer","sources"}:
        raise ValueError("unexpected schema")
    if not isinstance(obj["answer"],str) or not obj["answer"].strip():
        raise ValueError("invalid answer")
    if not isinstance(obj["sources"],list) or not all(isinstance(s,str) for s in obj["sources"]):
        raise ValueError("invalid sources")
    return obj

assert parse_answer('{"answer":"Example","sources":["doc-1"]}')["sources"] == ["doc-1"]
for invalid in ['not json','{"answer":3,"sources":[]}', '{"answer":"ok","sources":[]} trailing','{"answer":"ok","sources":[],"confidence":1}']:
    try: parse_answer(invalid)
    except ValueError: continue
    raise AssertionError("accepted invalid response")
print("PASS: validated schema and rejected malformed output")
