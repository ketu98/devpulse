from dataclasses import dataclass

@dataclass(frozen=True)
class Call:
    tool: str
    arguments: dict

def authorize(call, permitted_docs):
    # All model-generated tool requests are untrusted.
    if call.tool != "read_document" or set(call.arguments) != {"id"}:
        raise PermissionError("tool denied")
    if not isinstance(call.arguments["id"],str) or call.arguments["id"] not in permitted_docs:
        raise PermissionError("document denied")
    return "approved document content"

allowed={"doc-1"}
assert authorize(Call("read_document",{"id":"doc-1"}),allowed)
for call in [Call("delete_document",{"id":"doc-1"}),Call("read_document",{"id":"private"}),Call("read_document",{"id":"doc-1","extra":True})]:
    try: authorize(call,allowed)
    except PermissionError: continue
    raise AssertionError("unauthorized action")
print("PASS: independent tool and resource authorization")
