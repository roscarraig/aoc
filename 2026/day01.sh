#!/bin/bash

let "part1 = $(sort $1 | uniq -c | sort -n | tail -3 | awk '{print $2}' | tr '\n' ' ' | sed -e 's/ $//;s/ / * /g')"
let "part2 = $(sort $1 | uniq -c | sort -n | head -3 | awk '{print $2}' | tr '\n' ' ' | sed -e 's/ $//;s/ / * /g')"
echo Part 1: $part1
echo Part 2: $part2
