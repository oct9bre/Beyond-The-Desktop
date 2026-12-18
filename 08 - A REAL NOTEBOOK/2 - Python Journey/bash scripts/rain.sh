#!/bin/bash

awk '{print "record number: " NR ",", "feild number: "NF,",","row content: "$0}' hydro.txt 
