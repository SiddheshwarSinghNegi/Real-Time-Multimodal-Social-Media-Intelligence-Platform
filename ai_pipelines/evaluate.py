def accuracy_stub(y_true, y_pred):
    correct = sum(1 for a,b in zip(y_true,y_pred) if a==b)
    return correct/len(y_true)

if __name__ == "__main__":
    print(accuracy_stub(["p","n","p"],["p","n","n"]))
