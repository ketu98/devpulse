def evaluate_model_on_simple_task(model, test_data):
    """
    Evaluate a model on a simple task: classification of text as positive or negative.
    Uses a small dataset of labeled examples to compute accuracy.
    """
    correct = 0
    total = len(test_data)
    
    for text, label in test_data:
        # Model prediction (mocked for demo)
        prediction = model.predict(text)  # Assume model has .predict()
        if prediction == label:
            correct += 1
    
    accuracy = correct / total
    return accuracy

# Sample test data: (text, expected_label)
test_data = [
    ("I love this product", "positive"),
    ("This is terrible", "negative"),
    ("It's okay", "neutral"),
    ("Great experience!", "positive"),
    ("Worst purchase ever", "negative")
]

# Mock model with simple logic (for demonstration only)
def mock_model(text):
    if "love" in text.lower() or "great" in text.lower():
        return "positive"
    elif "terrible" in text.lower() or "worst" in text.lower():
        return "negative"
    else:
        return "neutral"

# Run evaluation
result = evaluate_model_on_simple_task(mock_model, test_data)
print(f"Model accuracy: {result:.2f}")
