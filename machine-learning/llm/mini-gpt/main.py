from tokenizer import CharTokenizer

def main():
    with open('data/input.txt', 'r') as fd:
        text = fd.read()


    tokenizer = CharTokenizer(text)

    # print(tokenizer.stoi)
    # print(tokenizer.itos)
    print(tokenizer.encode("hello"))
    print(tokenizer.decode([46, 43, 50, 50, 53]))
    print(tokenizer.decode(tokenizer.encode("hello")) == "hello")






if __name__ == "__main__":
    main()
