// C++17. Cyclic colours 0..5. Fixed-size streaming proof for 45 rows.
#include <array>
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <tuple>
using namespace std;
using Bits=uint64_t;
using Row=array<Bits,14>;
constexpr Bits ALL=(Bits(1)<<63)-2;
constexpr int C=63;
int size6(int n) {return __builtin_popcount(n);}
Bits one(int a){return Bits(1)<<a;}
int colour(int t){return 1<<(t%6);}
int block(int t,int l){
    int a=0;
    for(int i=0;i<l;i++)a|=colour(t+i);
    return a;
}
Bits positive[64],negative[64];
int m;
bool has(Bits v,int b){return v&one(b);}
void init(){
    for(int n=1;n<C;n++)for(int s=1;s<C;s++){
        if(!(n&s) || (n|s)==C)positive[n]|=one(s);
        if(!(n&(C^s)) || (n|(C^s))==C)negative[n]|=one(s);
    }
}
int changes(const Row &p,int s,int at=-1,int val=0,int at2=-1,int val2=0){
    int prev=0,c=0;
    for(int i=0;i<m;i++){
        int a=i==at?val:i==at2?val2:has(p[i],s)?1:has(p[i],C^s)?-1:0;
        if(a){c+=prev!=0&&prev!=a;prev=a;}
    }
    return c;
}
bool close_table(Row &p){
    for(;;){
        Row old=p;
        for(int i=0;i<m;i++){
            for(int a=1;a<C;a++)if(has(p[i],a)){
                int comp=C^a;
                if(has(p[i],comp))return false;
                for(int b=(comp-1)&comp;b;b=(b-1)&comp)
                    if(has(p[i],b))p[i]|=one(a|b);
            }
        }
        for(int a=1;a<32;a++){
            if(changes(p,a)>5)return false;
            for(int i=0;i<m;i++)if(!has(p[i],a)&&!has(p[i],C^a)){
                if(changes(p,a,i,1)>5)p[i]|=one(C^a);
                if(changes(p,a,i,-1)>5)p[i]|=one(a);
            }
        }
        if(old==p)return true;
    }
}
// Strict comparisons of |F_s| in a single row, plus transitivity.
using Rel=array<Bits,32>;
int signof(Bits v,int s){return has(v,s)?1:has(v,C^s)?-1:0;}
Rel less_than(Bits v){
    Rel a{};
    for(int s=1;s<32;s++)for(int t=1;t<32;t++){
        int x=signof(v,s),y=signof(v,t);
        if(!x||!y||s==t)continue;
        int S=x>0?s:C^s,T=y>0?t:C^t;
        if(((S&T)==S && has(v,T^S)) ||
           ((S&T)==T && has(v,C^(S^T))))a[s]|=one(t);
    }
    for(int t=1;t<32;t++)for(int s=1;s<32;s++)if(has(a[s],t))a[s]|=a[t];
    return a;
}
bool ratio_cycle(const Row& p){
    array<Rel,14> lt;
    for(int i=0;i<m;i++)lt[i]=less_than(p[i]);
    for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){
        Rel weak{},strict{};
        for(int s=1;s<32;s++)for(int t=1;t<32;t++)if(s!=t){
            if(has(lt[i][s],t)&&has(lt[j][t],s))strict[s]|=one(t);
            int a=signof(p[i],s),b=signof(p[j],s);
            if(!a||!b)continue;
            int v=signof(p[i],t)==a?C^t:t;
            if(signof(p[i],v)!=-a||signof(p[j],v)!=-b)continue;
            // R_s>R_t forces sign a at i and -b at j for some F_s+lambda F_v.
            Row sum{};
            for(int h=0;h<m;h++){
                int d=signof(p[h],s);
                if(d&&d==signof(p[h],v))sum[h]=one(d>0?1:62);
            }
            if(changes(sum,1,i,a,j,-b)>5)weak[s]|=one(t);
        }
        for(int a=1;a<32;a++)weak[a]|=strict[a];
        for(int b=1;b<32;b++)for(int a=1;a<32;a++)if(has(weak[a],b))weak[a]|=weak[b];
        for(int a=1;a<32;a++)for(int b=1;b<32;b++)
            if(has(strict[a],b)&&has(weak[b],a))return true;
    }
    return false;
}

// Stream prefixes; no list of paths. q counts positive runs minus 5 minus depth.
struct Key {int left,t,l,n,q;
    bool operator<(const Key& b)const{
        return tie(left,t,l,n,q)<tie(b.left,b.t,b.l,b.n,b.q);
    }
};
struct Bound {bool possible=false;array<Bits,6> need{};};
map<Key,Bound> memo;
const auto start_time=chrono::steady_clock::now();
void budget(){
    if(memo.size()>75000||chrono::steady_clock::now()-start_time>chrono::seconds(150))
        throw runtime_error("resource bound");
}
template<class F> void extend(Key k,F f){
    for(int l=1;l<=5;l++){
        int t=k.t+l;
        if(t+k.left-1>45||t+5*(k.left-1)<45)continue;
        int avail=C^block(k.t,l);
        for(int n=avail;n;n=(n-1)&avail){
            if(k.left>1 && !(n&colour(t)))continue;
            if(k.l && !(n&block(k.t-k.l,k.l)))continue;
            int q=k.l?k.q+size6(k.n&~n)-1:-size6(n);
            if(q>13-m)continue;
            f(Key{k.left-1,t,l,n,q});
        }
    }
}
const Bound& tail(Key k){
    auto it=memo.find(k);
    if(it!=memo.end())return it->second;
    budget();
    Bound w;
    if(!k.left)w.possible=k.t==45;
    else{
        w.need.fill(ALL);
        extend(k,[&](Key a){
            auto& h=tail(a);
            if(!h.possible)return;
            w.possible=true;
            Bits neg=negative[a.n];
            for(int j=0;j<6;j++){
                Bits flip=j?0:ALL;
                // Costs starting negative are those starting positive on complements.
                if(j){
                    Bits b=h.need[j-1]&positive[a.n];
                    while(b){flip|=one(C^__builtin_ctzll(b));b&=b-1;}
                }
                w.need[j]&=(h.need[j]&~neg)|(flip&neg);
            }
        });
    }
    return memo.emplace(k,w).first->second;
}
struct Prefix {Bits pos=0; array<Bits,5> count{};};
Row table;
array<int,14> lengths,negsets;
long long visits,full_count,closed_count,remaining;
void visit(Key k,Prefix p){
    if((++visits&4095)==0)budget();
    if(!k.left){
        if(++full_count>150000)throw runtime_error("table limit");
        Row cp=table;
        if(!close_table(cp))return;
        closed_count++;
        if(ratio_cycle(cp))return;
        if(++remaining<=4){
            cout<<"Unresolved: ";
            for(int i=0;i<m;i++)cout<<lengths[i]<<"/"<<negsets[i]<<" ";
            cout<<endl;
        }
        return;
    }
    extend(k,[&](Key a){
        const auto& h=tail(a);
        if(!h.possible)return;
        Prefix b=p;
        b.pos=(p.pos&~negative[a.n])|positive[a.n];
        // Store a change in BOTH complementary columns.
        Bits diff=p.pos&negative[a.n],flips=diff;
        while(diff){flips|=one(C^__builtin_ctzll(diff));diff&=diff-1;}
        if(flips&p.count[4])return;
        b.count[0]|=flips;
        for(int j=1;j<5;j++)b.count[j]|=p.count[j-1]&flips;
        if(b.pos&h.need[5])return;
        for(int j=0;j<5;j++)if(b.pos&b.count[j]&h.need[4-j])return;
        table[m-k.left]=positive[a.n];
        lengths[m-k.left]=a.l;
        negsets[m-k.left]=a.n;
        visit(a,b);
    });
}
int main(){
    init();
    m=12;
    Row good{},bad{};
    for(int i=0;i<m;i++){
        good[i]=positive[1<<(i/2)];
        bad[i]=positive[1<<(i%2)];
    }
    if(!close_table(good)||ratio_cycle(good)||close_table(bad))return 2;
    cout<<"controls ok"<<endl;
    for(m=9;m<=14;m++){
        memo.clear();
        visits=full_count=closed_count=remaining=0;
        visit({m,0,0,0,0},{});
        cout<<m<<" states="<<memo.size()<<" calls="<<visits<<" full="<<full_count
            <<" closed="<<closed_count<<" unresolved="<<remaining<<endl;
        if(remaining)return 1;
    }
}
