"""Rigorous real arithmetic: closed intervals with Decimal endpoints.

Every quantity we compute (log2 3, Lambda, bounds from the literature, ...) is
represented as an interval [lo, hi] that is *guaranteed* to contain the true
value.  This lets every comparison that a proof relies on be certified:
``a.certainly_lt(b)`` is True only if every point of ``a`` is below every point
of ``b``.

How the guarantee is obtained
-----------------------------
* +, -, *, / use Decimal contexts with directed rounding (ROUND_FLOOR for lower
  endpoints, ROUND_CEILING for upper endpoints).  Decimal's basic operations
  are correctly rounded in the context's rounding mode.
* ln and exp: Python's ``decimal`` documents ``ln()`` and ``exp()`` as
  "correctly rounded using the ROUND_HALF_EVEN rounding mode", i.e. the error is
  at most half a unit in the last place.  Stepping one representable number
  outward (``next_minus`` / ``next_plus``) therefore encloses the true value.
* Monotonicity of ln and exp maps interval endpoints to interval endpoints.

The working precision (in decimal digits) is global; raise it with
``set_precision`` before computing anything that needs more digits.
"""

from __future__ import annotations

from decimal import (
    MAX_EMAX,
    MIN_EMIN,
    ROUND_CEILING,
    ROUND_FLOOR,
    ROUND_HALF_EVEN,
    Context,
    Decimal,
)
from fractions import Fraction
from functools import lru_cache

_prec = 400
_DOWN: Context
_UP: Context
_NEAR: Context


def _make_contexts() -> None:
    global _DOWN, _UP, _NEAR
    kw = dict(prec=_prec, Emax=MAX_EMAX, Emin=MIN_EMIN)
    _DOWN = Context(rounding=ROUND_FLOOR, **kw)
    _UP = Context(rounding=ROUND_CEILING, **kw)
    _NEAR = Context(rounding=ROUND_HALF_EVEN, **kw)


_make_contexts()


def set_precision(digits: int) -> None:
    """Set the working precision (decimal digits) for all later operations."""
    global _prec
    _prec = int(digits)
    _make_contexts()


def precision() -> int:
    return _prec


def _dec_down(x) -> Decimal:
    if isinstance(x, Decimal):
        return _DOWN.plus(x)
    if isinstance(x, int):
        return _DOWN.plus(Decimal(x))
    if isinstance(x, Fraction):
        return _DOWN.divide(Decimal(x.numerator), Decimal(x.denominator))
    raise TypeError(type(x))


def _dec_up(x) -> Decimal:
    if isinstance(x, Decimal):
        return _UP.plus(x)
    if isinstance(x, int):
        return _UP.plus(Decimal(x))
    if isinstance(x, Fraction):
        return _UP.divide(Decimal(x.numerator), Decimal(x.denominator))
    raise TypeError(type(x))


class I:
    """A closed real interval [lo, hi] with Decimal endpoints."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        self.lo = _dec_down(lo)
        self.hi = _dec_up(hi)
        if self.lo > self.hi:
            raise ValueError(f"empty interval [{self.lo}, {self.hi}]")

    @staticmethod
    def of(x) -> "I":
        return x if isinstance(x, I) else I(x)

    @staticmethod
    def _raw(lo: Decimal, hi: Decimal) -> "I":
        r = object.__new__(I)
        r.lo, r.hi = lo, hi
        return r

    # ----- arithmetic -------------------------------------------------
    def __add__(self, o):
        o = I.of(o)
        return I._raw(_DOWN.add(self.lo, o.lo), _UP.add(self.hi, o.hi))

    __radd__ = __add__

    def __neg__(self):
        return I._raw(-self.hi, -self.lo)

    def __sub__(self, o):
        o = I.of(o)
        return I._raw(_DOWN.subtract(self.lo, o.hi), _UP.subtract(self.hi, o.lo))

    def __rsub__(self, o):
        return I.of(o) - self

    def __mul__(self, o):
        o = I.of(o)
        a, b, c, d = self.lo, self.hi, o.lo, o.hi
        if a >= 0 and c >= 0:
            return I._raw(_DOWN.multiply(a, c), _UP.multiply(b, d))
        lows = [_DOWN.multiply(x, y) for x in (a, b) for y in (c, d)]
        highs = [_UP.multiply(x, y) for x in (a, b) for y in (c, d)]
        return I._raw(min(lows), max(highs))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = I.of(o)
        c, d = o.lo, o.hi
        if c <= 0 <= d:
            raise ZeroDivisionError("division by an interval containing 0")
        a, b = self.lo, self.hi
        lows = [_DOWN.divide(x, y) for x in (a, b) for y in (c, d)]
        highs = [_UP.divide(x, y) for x in (a, b) for y in (c, d)]
        return I._raw(min(lows), max(highs))

    def __rtruediv__(self, o):
        return I.of(o) / self

    def __pow__(self, n: int):
        """Integer power of a positive interval (repeated directed multiplication)."""
        if not isinstance(n, int) or n < 0:
            raise ValueError("only non-negative integer powers; use powr()")
        if self.lo < 0:
            raise ValueError("integer power implemented for positive intervals only")
        lo, hi = Decimal(1), Decimal(1)
        blo, bhi = self.lo, self.hi
        while n:
            if n & 1:
                lo, hi = _DOWN.multiply(lo, blo), _UP.multiply(hi, bhi)
            n >>= 1
            if n:
                blo, bhi = _DOWN.multiply(blo, blo), _UP.multiply(bhi, bhi)
        return I._raw(lo, hi)

    # ----- transcendental functions ----------------------------------------
    def ln(self) -> "I":
        if self.lo <= 0:
            raise ValueError("ln of non-positive interval")
        lo = _NEAR.next_minus(_NEAR.ln(self.lo))
        hi = _NEAR.next_plus(_NEAR.ln(self.hi))
        return I._raw(lo, hi)

    def exp(self) -> "I":
        lo = _NEAR.next_minus(_NEAR.exp(self.lo))
        hi = _NEAR.next_plus(_NEAR.exp(self.hi))
        if lo < 0:
            lo = Decimal(0)
        return I._raw(lo, hi)

    def powr(self, y) -> "I":
        """self ** y for a positive interval self and real (interval) y."""
        return (I.of(y) * self.ln()).exp()

    # ----- comparisons (certified) -----------------------------------------
    def certainly_lt(self, o) -> bool:
        return self.hi < I.of(o).lo

    def certainly_le(self, o) -> bool:
        return self.hi <= I.of(o).lo

    def certainly_gt(self, o) -> bool:
        return self.lo > I.of(o).hi

    def certainly_ge(self, o) -> bool:
        return self.lo >= I.of(o).hi

    def certainly_positive(self) -> bool:
        return self.lo > 0

    # ----- misc ------------------------------------------------------------
    def mid(self) -> Decimal:
        return _NEAR.divide(_NEAR.add(self.lo, self.hi), 2)

    def width(self) -> Decimal:
        return _UP.subtract(self.hi, self.lo)

    def __float__(self):
        return float(self.mid())

    def fractions(self) -> tuple[Fraction, Fraction]:
        return Fraction(self.lo), Fraction(self.hi)

    def __repr__(self):
        return f"I({sci(self.lo)}, {sci(self.hi)})"


def sci(x, digits: int = 6) -> str:
    """Short scientific notation for a Decimal/int/float/I."""
    if isinstance(x, I):
        x = x.mid()
    x = Decimal(x) if not isinstance(x, Decimal) else x
    return f"{x:.{digits - 1}E}"


# ----- fundamental constants -------------------------------------------------
@lru_cache(maxsize=None)
def _ln_int(n: int, prec: int) -> I:
    return I(n).ln()


def ln(n) -> I:
    if isinstance(n, int):
        return _ln_int(n, _prec)
    return I.of(n).ln()


def LN2() -> I:
    return ln(2)


def LN3() -> I:
    return ln(3)


@lru_cache(maxsize=None)
def _delta(prec: int) -> I:
    return _ln_int(3, prec) / _ln_int(2, prec)


def delta() -> I:
    """delta = log 3 / log 2 = log2(3) = 1.5849625007..."""
    return _delta(_prec)


def log2(x) -> I:
    return I.of(x).ln() / LN2()


def pow2(x) -> I:
    """2 ** x for real (interval) x."""
    return (I.of(x) * LN2()).exp()
