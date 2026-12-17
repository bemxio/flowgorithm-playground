from base64 import b64encode
from random import randbytes, randint

# constants
AMOUNT = 5 # amount of tests to be generated

SIZE_MIN = 1 # minimum size of data
SIZE_MAX = 100 # maximum size of data

# generate encoding data
expected = open("encode_expected.txt", "w")

for i in range(1, AMOUNT + 1):
    data = randbytes(randint(SIZE_MIN, SIZE_MAX))

    with open(f"encode_data{i}.txt", "w") as file:
        for byte in data:
            file.write(f"{byte}\n")

    expected.write(f"{b64encode(data).decode()}\n")

expected.close()

# generate decoding data
data = open("decode_data.txt", "w")

for i in range(1, AMOUNT + 1):
    expected = randbytes(randint(SIZE_MIN, SIZE_MAX))

    with open(f"decode_expected{i}.txt", "w") as file:
        for byte in expected:
            file.write(f"{byte}\n")

    data.write(f"{b64encode(expected).decode()}\n")

data.close()