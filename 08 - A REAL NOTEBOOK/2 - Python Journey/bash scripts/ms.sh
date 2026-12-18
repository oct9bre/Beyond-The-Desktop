#!/bin/bash

    awk '{data[$1]+=$2} END {for (d in data) printf "Barrage: %-20s |:Total : %d m3\n",d, data[d]}' mes.txt
