// Independent check of §§3, 5 and 8. C++17, no input files.
// Enumerate integer starts rather than assembling words from odd positions.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

using namespace std;
void check(bool x) { if (!x) throw runtime_error("direct check failed"); }
int pow3(int n) { int p=1; while(n--) p*=3; return p; }

void verify(int s, int f, int cap, int twice_delta, int expected){
    const int d=1<<s, p=pow3(f);
    vector<int> state(d), weight(d), corr;
    vector<bool> allowed(d);
    for(int u=0; u<d; ++u) {
        int64_t x=u;
        int a=0;
        // Largest slope over suffixes ending at current position,
        // with denominator 2^t, including the empty suffix.
        int64_t top=1;
        for(int t=1;t<=s;++t){
            if (x%2){ x=3*x+1; ++a; top*=3; }
            x/=2;
            top=max<int64_t>(top,1LL<<t);
        }
        if(a!=f)continue;
        weight[u]=f;
        state[u]=int(x);
        allowed[u]=top<=cap*d;
        if(!allowed[u])continue;
        int64_t c=d*x-int64_t(p)*u;
        if(s==18 && c>16*p)continue;
        check(0<=c && c<=(s==18 ? 16*p : 13*d));
        corr.push_back(int(c));
    }
    check(int(corr.size())==expected);
    sort(corr.begin(),corr.end());
    vector<bool> seen(p);
    for(int b:corr) for(int a:corr){
        if(2*(b-a)<twice_delta*d)break;
        seen[((b-a)%p+p)%p]=true;
    }
    check(count(seen.begin(),seen.end(),true)==p);
    cout<<"Direct differences "<<s<<"/"<<f<<": "<<p<<" of "<<p<<"\n";
    if(s!=19)return;

    // The following calculation works on reached states only.
    auto gaps=[&](int g,bool restrict_suffix) {
        vector<int> result;
        for(int x=0;x<d;++x){
            int y=(x+g+d)%d;
            if(weight[x]!=f || weight[y]!=f)continue;
            if(restrict_suffix && (!allowed[x] || !allowed[y]))continue;
            int lift=(x+g-y)/d;
            result.push_back(state[y]+p*lift-state[x]);
        }
        return result;
    };
    set<int> reached={9};
    for(int k=0;k<3;++k) {
        set<int> next;
        for(int g:reached) {
            auto out=gaps(g,true);
            next.insert(out.begin(),out.end());
        }
        swap(next,reached);
    }
    for(int i=-16;i<=16;++i)check(reached.count(i));
    int any=d, nine=d;
    for(int g=2;g<=20;++g) {
        auto outputs=gaps(g,false);
        any=min(any,int(count_if(outputs.begin(),outputs.end(),[](int j){return 2<=j && j<=20;})));
        nine=min(nine,int(count(outputs.begin(),outputs.end(),9)));
    }
    check(any==2134 && nine==76);
    cout<<"Three blocks from 9 cover [-16,16]. Row minima "<<any<<" and "<<nine<<"\n";
}

int main() {
    verify(19,12,5,6,34849);
    verify(16,10,4,3,5670);
    verify(18,12,16,-16,17255);
    cout<<"PASS. Direct modular trajectories.\n";
}
