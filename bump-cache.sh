#!/bin/sh
# Give the data files a new ?v= token so browsers fetch them after an update.
# Run this in the repo root before committing any change to people.js or thumbs*.js.
cd "$(dirname "$0")"
v=$(date +%y%m%d%H%M)
sed -i.bak -E 's/(src="(people|thumbs[1-4])\.js)(\?v=[0-9]+)?"/\1?v='"$v"'"/g' index.html
sed -i.bak -E 's/(src="bg-(navy|maroon)\.svg)(\?v=[0-9]+)?"/\1?v='"$v"'"/g' index.html
rm -f index.html.bak
grep -o 'src="[a-z0-9-]*\.\(js\|svg\)?v=[0-9]*"' index.html
