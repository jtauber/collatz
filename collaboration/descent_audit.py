"""Recompute the reverse scan, plus a separate test at a different stride."""
from fractions import Fraction
from limits import LO2, LO3, SCALE

PERIOD = 10439860591
ODD = 6586818670


def scan(stride, depth, blocks):
    modulus = 3**depth
    limit = 1 << (stride+64)
    assert blocks*stride >= PERIOD
    residue = (-pow(2, -(blocks-1)*stride, modulus)) % modulus
    smallest = modulus
    for _ in range(blocks):
        smallest = min(smallest, residue)
        residue = (residue << stride) % modulus
    assert residue == modulus - (1 << stride)
    assert smallest > limit
    print(f"Stride {stride}, depth {depth}, {blocks:,} blocks covering "
          f"{blocks*stride:,} lengths, minimum has {smallest.bit_length()} bits")


if __name__ == "__main__":
    pin = Fraction(62, 1024) + Fraction(3, 128) + Fraction(437, 162)
    gap = Fraction((PERIOD*LO2-ODD*(LO3+1))*2**38, SCALE)
    assert pin < gap
    print(f"Endpoint test: {float(pin):.10f} < {float(gap):.10f}")
    assert ODD-4720510961-149 == 1866307560 > 2645
    # Deliberately change both the modulus and the partition.
    scan(512, 390, (PERIOD+511)//512)
    # Use one uninterrupted pass in place of Lean's independent batches.
    scan(4096, 2645, 623*4096)
