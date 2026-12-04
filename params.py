class DACParams:
    def __init__(self, dac: str):
        if len(dac) != 10 or not dac.isdigit():
            raise ValueError("DAC must be exactly 10 digits.")
        self.digits = [int(d) for d in dac]

    def get_digit(self, i: int) -> int:
        return self.digits[i % 10]
