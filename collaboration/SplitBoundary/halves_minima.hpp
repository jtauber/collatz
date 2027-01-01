// Shared by halves_ties.cpp and logtails.cpp, each a single translation unit.
#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using i64 = int64_t;
array<int,19> M;
array<vector<uint8_t>,18> trit2;

int cost(int i,int r) {
    if (!i) return 0;
    if (r%3==0) return 999;
    if (r%3==1) return 1+trit2[i][(2*r%M[i])/3];
    return trit2[i][r/3];
}

int solve(int i,int r) {
    assert(i>=1 && r%3);
    int e=3-r%3;
    int v=(((r<<e)-1)/3)%M[i-1];
    int best=4*i;
    while (e+i-1<best) {
        best=min(best,e+cost(i-1,v));
        v=(4*v+1)%M[i-1];
        e+=2;
    }
    return best;
}

int divide2(int v,int e,int mod) {
    for (int j=0;j<e;++j) v=(v+(v%2)*mod)/2;
    return v;
}

// Forward constants F_w(0) modulo 3^18 for every minimizing word,
// preserving lexicographic order and retaining repeated constants.
void visit(int i,int v,vector<int>& word,vector<int>& values) {
    if (!i) {
        int f=0;
        for (auto e=word.rbegin();e!=word.rend();++e)
            f=divide2((3*f+1)%M[18],*e,M[18]);
        values.push_back(f);
        return;
    }
    int s=cost(i,v),e=3-v%3,y=(((v<<e)-1)/3)%M[i-1];
    for (;e<=s-i+1;e+=2,y=(4*y+1)%M[i-1]) {
        if (e+cost(i-1,y)==s) {
            word.push_back(e);
            visit(i-1,y,word,values);
            word.pop_back();
        }
    }
}

void build() {
    M[0]=1;
    for (int i=1;i<=18;++i) M[i]=M[i-1]*3;
    for (int i=1;i<=17;++i) {
        trit2[i].reserve(M[i-1]);
        for (int r=2;r<M[i];r+=3) trit2[i].push_back(solve(i,r));
    }
}
