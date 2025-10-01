def clean_text(s: str) -> str:
    return " ".join(s.strip().split())

def main():
    raw = "  Hello   world   "
    print(clean_text(raw))

if __name__ == "__main__":
    main()
