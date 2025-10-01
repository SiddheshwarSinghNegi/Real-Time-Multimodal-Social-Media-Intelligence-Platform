def classify_text(text: str) -> dict:
    txt = text.lower()
    pos = any(w in txt for w in ["good","great","love"])
    neg = any(w in txt for w in ["bad","hate","awful"])
    label = "neutral"
    if pos and not neg: label = "positive"
    elif neg and not pos: label = "negative"
    return {"label":label,"score":0.9}

if __name__ == "__main__":
    print(classify_text("I love this"))
