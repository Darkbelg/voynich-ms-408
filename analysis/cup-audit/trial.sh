set -eu
tmp=$(mktemp -d)
g++ -std=c++17 -O3 -Wall -o "$tmp/read" extract.cpp -l:libtiff.so.6
g++ -std=c++17 -O3 -Wall -fopenmp -o "$tmp/score" forest.cpp
python3 benchmark.py
"$tmp/read" samples inputs/old-features.tsv <inputs/old.txt
cat results/visual.tsv inputs/old-features.tsv > inputs/combined-features.tsv
cat inputs/labels.tsv inputs/old-labels.tsv > inputs/combined-labels.tsv
OMP_NUM_THREADS=6 "$tmp/score" inputs/combined-features.tsv inputs/combined-labels.tsv inputs/combined-votes.tsv
python3 benchmark.py assess
