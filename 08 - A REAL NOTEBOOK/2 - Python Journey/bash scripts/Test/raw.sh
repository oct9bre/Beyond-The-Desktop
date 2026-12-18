#!/bin/bash

sed ' s/ ID: //g;s/ Name: //g;s/-/_/g;s/ Status: //g;s/ |/,/g ' raw.txt