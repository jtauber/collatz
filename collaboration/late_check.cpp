// Independent check of the late rows. Read B, H and G as decimal triples.
// Use GMP and literal substring search instead of Lean's position masks.
// The group boundary moves by floor(B/G) or that plus 1. Invert one
// common stride per row, then step the inverse as its modulus shrinks.
#include <gmpxx.h>
#include <algorithm>
#include <iostream>
#include <stdexcept>
#include <string>

using Word = unsigned long;

static void require(bool test) {
    if (!test) throw std::runtime_error("row verification failed");
}

static mpz_class pow3(Word n) {
    mpz_class x;
    mpz_ui_pow_ui(x.get_mpz_t(), 3, n);
    return x;
}

static mpz_class low(mpz_class x, Word bits) {
    mpz_fdiv_r_2exp(x.get_mpz_t(), x.get_mpz_t(), bits);
    return x;
}

// Lift by correcting the upper half, keeping the already-correct bits.
static mpz_class inverse(const mpz_class& z, Word D) {
    mpz_class u = 1;
    for (Word s=1; s<D; s*=2) {
        const Word d = std::min(D-s,s);
        mpz_class quotient = (low(z,s+d)*u) >> s;
        mpz_class correction = low(-low(quotient,d)*low(u,d),d);
        u += correction << s;
    }
    require(low(z*u,D)==1);
    return u;
}

static void row(Word B, Word H, Word G) {
    require(G>0 && G<B && H>B && G<1000 && H<2100000000);
    const Word stride=B/G;
    const mpz_class delta=inverse(pow3(stride),H-stride);
    mpz_class u=1;
    Word prev=1;
    for (Word i=0;i<G;++i) {
        const Word a=i*B/G+1, b=(i+1)*B/G, D=H-b;
        const mpz_class M=mpz_class(1)<<D;
        if (i==0) {
            u=((M << (1-D%2))+1)/3;
        } else {
            u=low(low(u,D)*low(delta,D),D);
            require(a-prev==stride || a-prev==stride+1);
            if (a-prev==stride+1) {
                while (u%3 != 0) u+=M;
                u/=3;
            }
        }
        prev=a;
        if (i==G-1) require(low(u*pow3(a),D)==1);
        if (485*b<=306*(H-1-B)) continue;
        const auto t=pow3(b-a);
        const Word size=mpz_sizeinbase(t.get_mpz_t(),2)+(B-b);
        require(size<D);
        const Word w=D-size;
        require(w>=44 && w<D);
        mpz_class x=u>>size;
        require(x>1 && u<M);
        auto bits=u.get_str(2);
        bits.insert(0,D-bits.size(),'0');
        bits.append(w,'0');
        // A length-w match starting at position l is the top of
        // (u << l) mod 2^D. Positions 1 through D include all shifts.
        for (int j=0;j<2;++j,--x) {
            auto pattern=x.get_str(2);
            pattern.insert(0,w-pattern.size(),'0');
            require(bits.find(pattern,1)==std::string::npos);
        }
    }
    std::cout << B << " bits, " << G << " groups passed" << std::endl;
}

int main(int argc, char** argv) {
    if (argc == 2 && std::string(argv[1]) == "--next") {
        row(601374787,919094643,3);
        row(1139015114,2041666041,2);
        return 0;
    }
    require(argc == 1);
    Word B,H,G;
    unsigned count=0;
    while (std::cin>>B>>H>>G) {
        row(B,H,G);
        ++count;
    }
    require(std::cin.eof() && count==7);
}
