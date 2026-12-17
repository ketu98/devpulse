from pathlib import Path
from tempfile import TemporaryDirectory

def chunks(text,size=8,overlap=2):
    if size<=0 or not 0<=overlap<size:
        raise ValueError("invalid chunk settings")
    words=text.split()
    for start in range(0,len(words),size-overlap):
        block=words[start:start+size]
        yield start," ".join(block)
        if start+size>=len(words): break

def ingest(path):
    return [{"source":path.name,"offset_words":i,"text":s} for i,s in chunks(path.read_text(encoding="utf-8"))]

with TemporaryDirectory() as folder:
    path=Path(folder)/"example.txt"
    path.write_text("one two three four five six seven eight nine ten",encoding="utf-8")
    result=ingest(path)
    assert len(result)==2 and result[1]["offset_words"]==6
    assert result[1]["text"].startswith("seven eight")
    assert result[0]["source"]=="example.txt"
    print("PASS: overlapping chunks with provenance")
