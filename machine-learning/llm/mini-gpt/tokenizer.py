class CharTokenizer:
    def __init__(self, text):
        self.stoi = {}
        self.itos = {}

        chars = sorted(set(text))

        for i, c in enumerate(chars):
            self.stoi[c] = i
            self.itos[i] = c

    def encode(self, s) -> list:
        result = []
        for c in s:
            result.append(self.stoi[c])
        return result

    def decode(self, l) -> str:
        result = ""
        for i in l:
            result += self.itos[i]
        return result
