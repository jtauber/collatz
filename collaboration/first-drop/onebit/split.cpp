// Exact last-bit votes for the tied count by joining two residue lists.
// clang++ -O3 -std=c++17 split.cpp -o split && ./split 67 5
// The optional last argument fixed or adaptive selects a cross-check.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <stdexcept>
#include <vector>
using namespace std;
using I = int64_t;
using U = __uint128_t;
using Word = uint64_t;
using Bins = array<I,8>;
void check(bool v){ if(!v) throw runtime_error("failed consistency check"); }
constexpr int label[8] = {1,-1,1,-1,1,1,-1,-1};
constexpr int limit=70;
constexpr U third=(~U(0)/3)*2+1;
int c[limit+5], n, k, m, s, splitWeight, leftEnd, leftWeight;
I entries, batches;
string decimal(U x){
    if(x<10)return string(1,char('0'+x));
    return decimal(x/10)+char('0'+x%10);
}
U inv[limit+5];
I forwardCount[limit+2][limit+2], backwardCount[limit+2][limit+2];
vector<Word> head, tail;
Bins out[2];
Word lowmask;
// Store high bits in the bottom three positions so the natural order
// is by the part of the sum which can cause a carry.
Word pack(U u){ return (Word(u & lowmask)<<3) | ((u>>s)&7); }

void leftWords(int i, int a, U value){
    if(a<c[i] || a+leftEnd-i<leftWeight)return;
    if(a==leftWeight){head.push_back(pack(value>>m)); return;}
    leftWords(i+1,a,value);
    if(a<leftWeight)leftWords(i+1,a+1,value-(inv[a+1]<<i));
}
void rightWords(int i, int a, U value){
    if(a<c[i] || a<splitWeight || a>splitWeight+i-m)return;
    if(a==splitWeight){tail.push_back(pack(value>>m)); return;}
    rightWords(i-1,a,value);
    if(a>splitWeight)rightWords(i-1,a-1,value-(inv[a]<<(i-1)));
}

void sortWords(vector<Word>& v){
    if(v.size()<10000){sort(v.begin(),v.end());return;}
    vector<Word> tmp(v.size());
    for(int i=0;i<s+3;i+=10){
        size_t cnt[1024]={};
        for(Word w:v)++cnt[(w>>i)&1023];
        size_t start=0;
        for(auto& z:cnt){size_t a=z;z=start;start+=a;}
        for(Word w:v)tmp[cnt[(w>>i)&1023]++]=w;
        v.swap(tmp);
    }
}
void join(int last){
    // Prefix entries with a carry contribute to the next high bin.
    // As the tail residue increases, each prefix changes bins only once.
    sortWords(tail);
    Bins live{};
    for(auto x:head)++live[x&7];
    size_t i=head.size();
    Word unit=Word(1)<<s;
    for(Word y:tail){
        auto threshold=unit-(y>>3);
        while(i && (head[i-1]>>3)>=threshold){
            auto h=head[--i]&7;
            --live[h];++live[(h+1)&7];
        }
        for(int j=0;j<8;++j)out[last][(j+y)&7]+=live[j];
    }
}
I vote(int bit, int bin, int w){
    I total=0;
    for(int q=0;q<8;++q) for(int i=0;i<w;++i)
        total+=out[bit][q]*label[((k%2?3:1)*(bin-q+i+8))%8];
    return total;
}
// A batch fixes the middle bits between (i,a) and (j,b).
// Its whole contribution to the source residue is included in offset.
void batch(int i,int a,int j,int b,U offset){
    if(a<0 || a>i || a<c[i] || b>k || b<c[j])return;
    I L=forwardCount[i][a], R=backwardCount[j][b];
    if(!L || !R)return;
    if(L>(n==70 ? 110000000 : 36000000)){
        batch(i-1,a,j,b,offset);
        batch(i-1,a-1,j,b,offset-(inv[a]<<(i-1)));
        return;
    }
    if(R>(n==70 ? 140000000 : 48000000)){
        batch(i,a,j+1,b,offset);
        batch(i,a,j+1,b+1,offset-(inv[b+1]<<j));
        return;
    }
    check(j<n && n-j<=60);
    ++batches;entries+=L+R;
    if(n==70)cerr<<"batch "<<batches<<" entries "<<entries<<"\n";
    m=j;s=n-j;leftEnd=i;leftWeight=a;splitWeight=b;
    lowmask=(Word(1)<<s)-1;
    head.clear();head.reserve(L);
    leftWords(0,0,offset);
    check(I(head.size())==L);
    sortWords(head);
    I total=0;
    for(int bit:{0,1}){
        tail.clear();tail.reserve(R);
        rightWords(n-1,k-bit,bit ? 0-(inv[k]<<(n-1)):0);
        total+=tail.size();
        join(bit);
    }
    check(total==R);
}
void solve(int depth,int shift,bool adaptive,int split){
    U offset=0-(U(shift)<<(n-depth));
    entries=batches=0;
    out[0]={};out[1]={};
    if(adaptive){
        // Along a path forward counts are nondecreasing and backward
        // counts are nonincreasing. Partition by their unique crossing edge.
        for(int i=0;i<n;++i)for(int a=c[i];a<=min(k,i);++a){
            if(forwardCount[i][a]>backwardCount[i][a])continue;
            for(int bit:{0,1}){
                int b=a+bit;
                if(forwardCount[i+1][b]>backwardCount[i+1][b])
                    batch(i,a,i+1,b,offset-(bit?(inv[b]<<i):0));
            }
        }
    }else{
        for(int a=c[split];a<=min(k,split);++a)batch(split,a,split,a,offset);
    }
    for(int b:{0,1}){
        I sum=0;
        for(I x:out[b])sum+=x;
        check(sum==forwardCount[n-1][k-b]);
    }
    cout<<"bins "<<n<<" "<<k<<" "<<(adaptive?0:split)<<" "<<depth<<" "<<shift;
    for(auto& v:out)for(I x:v)cout<<" "<<x;
    cout<<"\n";
    cout<<"work "<<n<<" "<<batches<<" "<<entries<<"\n"<<flush;
}
void date(bool adaptive){
    for(int i=0;i<=n;++i)fill_n(backwardCount[i],limit+2,I(0));
    backwardCount[n][k]=1;
    // a>i cannot occur. Counting arbitrary suffixes from those unreachable
    // states would exceed signed 64 bits at n=70.
    for(int i=n-1;i>=0;--i)for(int a=c[i];a<=min(i,k);++a)
        backwardCount[i][a]=backwardCount[i+1][a]+backwardCount[i+1][a+1];
    check(backwardCount[0][0]==forwardCount[n][k]);
    I least=INT64_MAX;
    for(int i=max(1,n-60);i<n;++i){
        I cost=0;
        for(int a=c[i];a<=min(i,k);++a)if(backwardCount[i][a]){
            I z=forwardCount[i][a]+backwardCount[i][a];
            if(z>=least-cost){cost=least;break;}
            cost+=z;
        }
        if(cost<least){m=i;least=cost;}
    }
    const int split=m;
    cout<<"date "<<n<<" "<<k<<" "<<m<<" "<<least<<" "<<forwardCount[n-1][k]<<" "<<forwardCount[n-1][k-1]<<"\n";
    bool found[2]={};
    for(int d=0;d<=(n>59?1:min(n,6));++d)for(int sh=d?1:0;sh<(1<<d);sh+=2){
        solve(d,sh,adaptive,split);
        for(int w:{1,3}){
            for(int j=0;j<8;++j){
                I a=vote(0,j,w),b=vote(1,j,w);
                if((a<0&&b>0)||(a>0&&b<0)){
                    if(!found[w/2])cout<<"win "<<n<<" "<<w<<" "<<decimal((U(j)<<n)+(U(sh)<<(n-d)))<<" "<<a<<" "<<b<<"\n";
                    found[w/2]=true;break;
                }
            }
        }
        if(found[0]&&found[1]){cout<<flush;return;}
    }
    cout<<"grid-miss "<<n<<" "<<found[0]<<" "<<found[1]<<"\n"<<flush;
}
int main(int argc, char** argv){
    int stop=argc>1?stoi(argv[1]):29;
    int start=argc>2?stoi(argv[2]):2;
    string mode=argc>3 ? argv[3] : "auto";
    check(mode=="fixed" || mode=="adaptive" || mode=="auto");
    check(2<=start && start<=stop && stop<=limit && third*3==1);
    U pow=1;
    inv[0]=1;forwardCount[0][0]=1;
    for(int i=1;i<=stop;++i){
        inv[i]=inv[i-1]*third;
        c[i]=c[i-1];if(pow<(U(1)<<i)){pow*=3;++c[i];}
        for(int a=c[i];a<=i;++a)
            forwardCount[i][a]=forwardCount[i-1][a]+forwardCount[i-1][a-1];
        if(i>=start && pow>(U(2)<<i) && 3*pow<(U(8)<<i)){
            n=i;k=c[n];date(mode=="auto" ? i>59 : mode=="adaptive" && i>=10);
        }
    }
}
