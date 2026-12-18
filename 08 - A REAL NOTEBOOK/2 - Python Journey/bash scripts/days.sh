#!/bin/bash

awk 'BEGIN {print "--Water Report--"} {print $1,":",$2*1.1} END {print "--End Of Report--"} ' days.txt