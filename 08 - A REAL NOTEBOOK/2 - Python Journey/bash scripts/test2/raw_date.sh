#!/bin/bash

sed 's/ID://g;s/| NAME://g;s/| LEVEL://g ;s/-/_/g ;s/ /,/g' raw_data.txt | python3 script.py 

