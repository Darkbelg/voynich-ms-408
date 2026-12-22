// Rank image discrepancies. The scorer sees only sampled colours, never the number
// of guides in a stretch, neighbouring groups, rectangle size or a passage ID.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <sstream>
#include <vector>
#include <iomanip>
using namespace std;
constexpr int K=6,features=361,trees=96;
using Counts=array<int,K>;
using Votes=array<double,K>;
struct Sample{
    array<uint8_t,features> values{};
    int site,part,scan,fold,label;
};
vector<Sample> samples;
struct Node {
    Votes prob{};
    int col=-1,split=0,child[2]{-1,-1};
};
double purity(const Counts& c,int n){
    double p=0;
    for(auto count:c)p+=count*count;
    return p/n;
}
struct Forest {
    mt19937 gen;
    vector<Node> nodes;
    vector<int> train;
    Forest(int seed):gen(seed){}
    int fit(int start,int end,int depth){
        int node=nodes.size();
        nodes.emplace_back();
        Counts y{};
        int n=end-start;
        for(int i=start;i<end;i++)y[samples[train[i]].label]++;
        for(int i=0;i<K;i++)nodes[node].prob[i]=double(y[i])/n;
        if(n<11||depth>=19||*max_element(y.begin(),y.end())==n)return node;
        int col=-1,cut=-1;
        double best=purity(y,n)+1e-8;
        for(int j=0;j<20;j++){
            int c=gen()%features;
            int lo=256,hi=-1;
            for(int i=0;i<8;i++){
                int v=samples[train[start+gen()%n]].values[c];
                lo=min(lo,v);hi=max(hi,v);
            }
            if(lo==hi)continue;
            int threshold=lo+gen()%(hi-lo);
            Counts l{},r=y;
            int k=0;
            for(int i=start;i<end;i++){
                auto& s=samples[train[i]];
                if(s.values[c]<=threshold){l[s.label]++;r[s.label]--;k++;}
            }
            if(k<3||n-k<3)continue;
            double z=purity(l,k)+purity(r,n-k);
            if(z>best){best=z;cut=threshold;col=c;}
        }
        if(col==-1)return node;
        int mid=partition(train.begin()+start,train.begin()+end,[&](int i){return samples[i].values[col]<=cut;})-train.begin();
        nodes[node].col=col;nodes[node].split=cut;
        int a=fit(start,mid,depth+1),b=fit(mid,end,depth+1);
        nodes[node].child[0]=a; nodes[node].child[1]=b;
        return node;
    }
    Votes predict(const Sample& s)const{
        int node=0;
        while(nodes[node].col>=0){
            auto& n=nodes[node];
            node=n.child[s.values[n.col]>n.split];
        }
        return nodes[node].prob;
    }
};
int main(int argc,char** argv){
    ifstream input(argc>1 ? argv[1] : "results/visual.tsv"),labels(argc>2 ? argv[2] : "inputs/labels.tsv");
    string line;
    while(getline(input,line)){
        Sample s{};
        istringstream f(line);
        double paper,contrast,link;
        int i,j,n;
        f>>i>>j>>n>>paper>>contrast>>link;
        labels>>s.site>>s.part>>s.scan>>s.fold>>s.label;
        assert(labels&&s.site==i&&s.part==j&&s.scan==n);
        for(auto& col:s.values){
            int z;
            f>>z;
            assert(f&&z>=-18&&z<=198);
            col=z+18;
        }
        int extra;
        assert(!(f>>extra));
        samples.push_back(s);
    }
    vector<Votes> tally(samples.size());
    #pragma omp parallel for schedule(dynamic)
    for(int job=0;job<10;job++){
        int fold=job%5,individual=job/5;
        Forest tree(408101+job);
        vector<int> test,eligible;
        for(int i=0;i<(int)samples.size();i++){
            auto& s=samples[i];
            if((s.part>0)!=individual)continue;
            if(s.fold==fold)test.push_back(i);
            else if(s.label>=0)eligible.push_back(i);
        }
        for(int k=0;k<trees;k++){
            tree.nodes.clear();tree.train=eligible;
            shuffle(tree.train.begin(),tree.train.end(),tree.gen);
            tree.fit(0,tree.train.size()*4/5,0);
            for(int i:test){
                Votes v=tree.predict(samples[i]);
                for(int j=0;j<K;j++)tally[i][j]+=v[j]/trees;
            }
        }
        #pragma omp critical
        cerr<<"fold "<<fold<<" individual "<<individual<<" train "<<eligible.size()<<" held "<<test.size()<<endl;
    }
    ofstream out(argc>3 ? argv[3] : "results/votes.tsv");
    out<<"site\tordinal\tscan\tfold\tearlier\timage\tshare\tG296\tG2\tG2+G296\tG296+G296\tG2+G296+G296\tG296+G296+G296\n";
    for(size_t i=0;i<samples.size();i++){
        auto& s=samples[i];
        auto& v=tally[i];int top=max_element(v.begin(),v.end())-v.begin();
        assert(abs(accumulate(v.begin(),v.end(),0.)-1)<1e-6);
        out<<s.site<<'\t'<<s.part<<'\t'<<s.scan<<'\t'<<s.fold<<'\t'<<s.label<<'\t'<<top<<'\t'<<setprecision(7)<<v[top];
        for(double q:v)out<<'\t'<<q;
        out<<'\n';
    }
}
