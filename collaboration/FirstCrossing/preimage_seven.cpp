// Short pieces of a closed prefix. Adapted from closed_paths.cpp.
// Inverse checks use only the small-start bound and exact closure.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using U=unsigned __int128;
using I=unsigned long long;
constexpr U one=1, safe=one<<126;
#ifndef SMALL
constexpr U N=U(28)*1000000000000000000ULL,G=(one<<80)-1;
constexpr int threshold=424380;
#else
constexpr U N=8192,G=32767;
#ifndef TH
#define TH 50000
#endif
constexpr int threshold=TH;
#endif
constexpr int scale=100000;
int coeff[129], length[8], stop, part=0, parts=1;
U base[8], step[8];
constexpr int depth=9;
int mod[depth+1], cap[8], adj[8];
U floor_x[depth+1][19683];
void build() {
    mod[0]=1; floor_x[0][0]=N;
    cap[0]=scale; adj[0]=scale/2;
    for(int t=1;t<=7;t++) {
        cap[t]=std::max(cap[t-1]+scale/2,adj[t-1]+scale);
        adj[t]=std::max(cap[t-1]+scale/4,adj[t-1]+scale/2);
    }
    for(int k=1;k<=depth;k++) {
        mod[k]=mod[k-1]*3;
        for(int r=0;r<mod[k];r++) {
            U bound=N;
            for(int e=1;e<=14;e++) {
                int v=(r<<e)%mod[k];
                if(v%3==1) {
                    U x=floor_x[k-1][v/3];
                    bound=std::max(bound,(3*x+1)>>e);
                }
            }
            floor_x[k][r]=bound;
        }
    }
}
I nodes[8], leaves, wide;

// Each contribution is strictly less than this many units of 10^-5.
inline int term(U x,int a) {
    assert(x>N && a>=0 && a<=128);
    if(x>scale*N) return 1;
#ifdef SMALL
    return int((N*coeff[a])/x)+1;
#else
    constexpr U unit=one<<32;
    constexpr I numer=I((N+unit-1)/unit);
    static_assert(numer*U(scale)<(one<<63) && N>unit && scale*N/unit<(one<<63));
    return int((numer*coeff[a])/I(x>>32))+1;
#endif
}
void emit(int j,U index,bool big) {
    printf("%c",big?'W':'L');
    for(int l=0;l<=j;l++) {
        U x=base[l]+index*step[l];
        printf(" %llx%016llx",I(x>>64),I(x));
    }
    puts("");
    if(big) ++wide; else ++leaves;
}
// At depth j all previous starts are base[l]+step[l]*i, 0<=i<count.
// Their strides are zero when count is one. The current variable is odd.
void visit(int j,U count,int digits) {
    ++nodes[j];
    U x=base[j],s=step[j];
    assert(x>N && (x&1) && count && (count==1 ? s==0 : s%4==2));
    int remain=stop-j;
    int target=threshold;
    for(int l=0;l<j;l++) target-=term(base[l],length[l]);
    if(target>=cap[remain]) return;
    int full=term(x,128);
    if(remain) {
        if(target>=std::max(full+adj[remain-1],
                       std::min(full,scale/2)+cap[remain-1])) return;
    } else if(target>=full) return;
    int need=target-remain*scale;
    if(count==1) {
        while(j<stop) {
            if(x<=floor_x[depth][x%mod[depth]]) return;
            U start=x;
            int a=0;
            do {
                if(x>=safe) { emit(j,0,true);return; }
                x=(3*x+1)>>1; ++a;
            } while(x&1);
            need+=scale-term(start,a);
            if(need>=scale) return;
            if(x%4==0 && (start-1)/2<=floor_x[depth][((start-1)/2)%mod[depth]]) return;
            do { x>>=1; } while(!(x&1));
            if(x<=N || (j+1==stop && x>=G) || (need>=0 && term(x,128)<=need)) return;
            ++j;
            base[j]=x; step[j]=0; ++nodes[j];
        }
        // The odd-run exit has to reach 2G before a halving.
        U peak=x;
        while(peak&1) {
            if(peak>=2*G) break;
            peak=(3*peak+1)>>1;
        }
        if(peak>=2*G) emit(j,0,false);
        return;
    }
    if(j==stop) {
        auto score = [&](U i) {
            int value=term(x+s*i,128);
            for(int l=0;l<j;l++) value+=term(base[l]+step[l]*i,length[l]);
            return value;
        };
        // At fixed previous letters the upper score is nonincreasing.
        if(count>1 && score(count-1)<=threshold) {
            U l=0,r=count-1;
            while(l+1<r) {
                U k=(l+r)/2;
                if(score(k)>threshold) l=k; else r=k;
            }
            count=r;
        }
        // Separate dyadic ranges so the peak bound uses a local upper end.
        unsigned v=1,w=unsigned(s>>1);
        for(int i=0;i<5;i++) v*=2-w*v;
        for(U left=0;left<count;) {
            U start=x+s*left;
            U right=s ? std::min(count,1+left+start/s) : count;
            U hi=x+s*(right-1),peak=hi;
            assert(hi<G);
            int a=0;
            while(peak<2*G) {
                assert(a<31 && peak<safe);
                peak=(3*(peak|1)+1)>>1; ++a;
            }
            U jump=one<<(a-1),first=left;
            if(right>left+1) {
                first+=(-unsigned((start+1)>>1)*v)&(jump-1);
            } else if((start+1)%(2*jump)) first=right;
            for(U i=first;i<right;i+=jump) {
                assert(score(i)>threshold && (x+s*i+1)%(2*jump)==0);
                emit(j,i,false);
            }
            left=right;
        }
        return;
    }
    // Read one bit at a time. The index at entry to this call is u+v*t.
    U u=0,v=count==1 ? 0 : 1;
    U twice=2*floor_x[digits][((x-1)/2)%mod[digits]]+1;
    for(int a=1;;++a) {
        if(x+(count-1)*s>=safe) {assert(count==1);emit(j,u,true);return;}
        assert(a<=127 && s<safe);
        x=(3*x+1)>>1; s*=3;
        // The odd steps leave an even value at index parity x%2.
        if(j==0 && (a-1)%parts==part) {
            fprintf(stderr,"first %d leaves %llu wide %llu last %llu\n",a,leaves,wide,nodes[stop]);
        }
        if((j>0 || (a-1)%parts==part) && (x&1)<count &&
           term(base[j]+step[j]*u,a)+cap[remain-1]>target) {
            length[j]=a;
            U e=x&1, y=x+e*(s>>1), i=u+v*e;
            U size=1+(count-1-e)/2, m=size==1 ? 0 : 2*v, z=size==1 ? 0 : s;
            // Cut to the first odd quotient. Continue the complementary even class.
            int after=std::min(depth,digits+a);
            int b=0;
            while(y+(size-1)*z>2*N) {
                ++b;
                if(b==2) {
                    U first=base[j]+step[j]*i;
                    if(first<=twice) {
                        U delta=step[j]*m;
                        if(!delta) break;
                        U skip=1+(twice-first)/delta;
                        if(skip>=size) break;
                        y+=skip*z; i+=skip*m; size-=skip;
                        if(size==1) m=z=0;
                    }
                    int rest=target-term(base[j]+step[j]*i,a);
                    if(rest>=cap[remain-1]) break;
                    for(int l=0;l<j;l++)
                        rest+=term(base[l],length[l])-term(base[l]+step[l]*i,length[l]);
                    if(rest>=cap[remain-1]) break;
                }
                y>>=1;
                U bit=1-(y&1);
                if(bit<size) {
                    U first=y+bit*(z>>1),cnt=1+(size-1-bit)/2;
                    U upper=j+1==stop ? G-1 : ~U(0);
                    U lower=floor_x[after][first%mod[after]];
                    if(first<=upper && first+(cnt-1)*z>lower) {
                        U left=first>lower ? 0 : 1+(lower-first)/z;
                        if(first+(cnt-1)*z>upper) cnt=1+(upper-first)/z;
                        if(left<cnt) {
                            U start=i+m*(bit+2*left), stride=cnt-left==1 ? 0 : 2*m;
                            U save[8],old[8];
                            for(int l=0;l<=j;l++) {
                                save[l]=base[l];old[l]=step[l];
                                base[l]+=start*step[l];step[l]*=stride;
                            }
                            base[j+1]=first+left*z;step[j+1]=cnt-left==1 ? 0 : z;
                            visit(j+1,cnt-left,after);
                            for(int l=0;l<=j;l++){base[l]=save[l];step[l]=old[l];}
                        }
                    }
                }
                U keep=y&1;
                if(keep>=size) break;
                y+=keep*(z>>1); i+=keep*m; size=1+(size-1-keep)/2;
                m=size==1 ? 0 : 2*m; if(size==1) z=0;
            }
        }
        U keep=1-(x&1);
        if(keep>=count) return;
        x+=keep*(s>>1);u+=keep*v;count=1+(count-1-keep)/2;
        v=count==1 ? 0 : 2*v; if(count==1) s=0;
    }
}
int main(int argc,char **argv){
    assert(argc==2 || argc==4);
    if(argc==4) {
        part=atoi(argv[2]);parts=atoi(argv[3]);
        assert(0<=part && part<parts && parts<=80);
    }
    stop=atoi(argv[1]);assert(1<=stop && stop<=7);
    U p=1,q=1;
    for(int a=0;a<=128;a++){
        if(a<=40) {coeff[a]=scale-int(scale*q/p);p*=3;q*=2;}
        else coeff[a]=scale;
    }
    static_assert(G-N>4);
    build();base[0]=N+1;step[0]=2;visit(0,(G-1-N)/2,0);
    printf("counts %d",stop);
    for(int l=0;l<=stop;l++) printf(" %llu",nodes[l]);
    printf(" leaves %llu wide %llu\n",leaves,wide);
}
