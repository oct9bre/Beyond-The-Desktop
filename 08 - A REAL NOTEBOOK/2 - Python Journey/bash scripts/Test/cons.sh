#!/bin/bash

awk 'data[$1]+=$2 (for d in data){print d} ' cons.txt