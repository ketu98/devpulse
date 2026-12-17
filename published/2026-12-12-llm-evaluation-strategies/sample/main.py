from collections import Counter

def evaluate(predict, examples):
    if not examples:
        raise ValueError("empty evaluation set")
    confusion = Counter((label, predict(text)) for text, label in examples)
    labels = sorted({label for label, _ in confusion} | {guess for _, guess in confusion})
    accuracy = sum(confusion[label, label] for label in labels) / len(examples)
    f1s = []
    for label in labels:
        tp = confusion[label, label]
        fp = sum(confusion[other, label] for other in labels if other != label)
        fn = sum(confusion[label, other] for other in labels if other != label)
        f1s.append(2 * tp / (2 * tp + fp + fn) if tp + fp + fn else 0)
    return accuracy, sum(f1s) / len(f1s)

examples = [("great", "positive"), ("awful", "negative"), ("okay", "neutral"), ("not great", "negative")]
def mock_predict(text):
    return "positive" if "great" in text else "negative" if "awful" in text else "neutral"

accuracy, macro_f1 = evaluate(mock_predict, examples)
assert accuracy == .75 and abs(macro_f1 - 7/9) < 1e-9
print(f"accuracy={accuracy:.2f}, macro-F1={macro_f1:.2f}")
