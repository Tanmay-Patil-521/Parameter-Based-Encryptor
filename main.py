import sys
from encoder import Encoder


def usage():
    print("Usage:")
    print(" python main.py encode file.txt 1234567890")
    print(" python main.py decode file.txt.enc 1234567890")
    print(" python main.py gui")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        usage()
        exit()

    cmd = sys.argv[1]

    if cmd == "gui":
        from gui import App
        App().run()
        exit()

    if len(sys.argv) < 4:
        usage()
        exit()

    mode = sys.argv[1].lower()
    file = sys.argv[2]
    dac = sys.argv[3]

    enc = Encoder(dac)

    if mode == "encode":
        print("Encoded ->", enc.encode_file(file))
    elif mode == "decode":
        print("Decoded ->", enc.decode_file(file))
    else:
        usage()
