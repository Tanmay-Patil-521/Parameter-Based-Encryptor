from params import DACParams


class CryptoCore:
    def __init__(self, dac: str):
        self.params = DACParams(dac)

    def encode_text(self, text: str) -> str:
        out = []
        for i, ch in enumerate(text):
            shift = self.params.get_digit(i)
            out.append(chr((ord(ch) + shift) % 256))
        return "".join(out)

    def decode_text(self, text: str) -> str:
        out = []
        for i, ch in enumerate(text):
            shift = self.params.get_digit(i)
            out.append(chr((ord(ch) - shift) % 256))
        return "".join(out)
