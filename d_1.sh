#! /usr/bin/bash

cat 1.txt | sort | uniq -c | sort | head -n 3 | awk 'BEGIN {product=1} {product *= $2} END {print product}'
