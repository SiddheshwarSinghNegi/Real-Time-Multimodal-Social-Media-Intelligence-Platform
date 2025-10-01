def detect_objects_stub(path: str):
    return [{"label":"person","score":0.91}]

if __name__ == "__main__":
    print(detect_objects_stub("img.jpg"))
