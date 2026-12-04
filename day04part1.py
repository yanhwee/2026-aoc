from functools import partial
from sys import stdin

def get_input() -> list[str]:
    return [line.strip() for line in stdin]

def solve(barcodes: list[str]):

    def has_seq_len(barcode: str, k: int):

        def str_multiples_equal(i: int):
            colors = [c for c in barcode[i::k] if c != '?']
            return all(colors[0] == c for c in colors[1:])

        return all(map(str_multiples_equal, range(k)))

    def get_seq_len(barcode: str):

        seq_lens = filter(partial(has_seq_len, barcode),
                          range(1, len(barcode)))

        return next(seq_lens, len(barcode))

    return sum(map(get_seq_len, barcodes))
    

if __name__ == '__main__':
    print(solve(get_input()))