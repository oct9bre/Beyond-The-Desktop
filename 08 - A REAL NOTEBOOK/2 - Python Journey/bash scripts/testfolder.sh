#!/bin/bash

echo "Your Here $(pwd)"  
read -p "Enter File Name :"s NAME 
mkdir -v $NAME $pwd

touch $NAME/note.txt
echo "Now i Understand" > $NAME/note.txt


 


