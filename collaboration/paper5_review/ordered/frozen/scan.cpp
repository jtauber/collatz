#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std;
using ll=long long;
vector<int> st;
int s,f;
ll cap;
void fillA(int j,int b,ll x) {
  if(b==0){st.push_back(x);return;}
  for(;j+b<=s;++j)fillA(j+1,b-1,3*x+(1LL<<j));
}
int main(int argc,char**argv){
 for(int a=1;a<argc;++a){
  s=atoi(argv[a])/100;f=atoi(argv[a])%100;
  int p=1;for(int j=0;j<f;++j)p*=3;
  st.clear();fillA(0,f,0);
  sort(st.begin(),st.end());
  vector<int> hi(p,-1);
  for(unsigned i=0;i<st.size();i++)for(unsigned j=0;j<i;++j){
    int d=st[i]-st[j];int &t=hi[d%p];if(t<d)t=d;
  }
  printf("%d %d ratio %.5f count %lu min %.6f misses %ld zero %.4f\n",s,f,p*1./(1<<s),st.size(),*min_element(hi.begin(),hi.end())*1./(1<<s),count(hi.begin(),hi.end(),-1),hi[0]*1./(1<<s));fflush(stdout);
 }
}
