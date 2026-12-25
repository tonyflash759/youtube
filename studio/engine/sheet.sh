# usage: bash sheet.sh vN "t,.. t,.. t,.. t,.." cols x rows
cd /tmp/claude-0/s/954061900213/scratchpad/$1/web; rm -rf sheet; for a in $2; do node render.js s $a & done; wait
ffmpeg -v error -y -pattern_type glob -i 'sheet/*.jpg' -vf scale=290:516,tile=$3:padding=6 -frames:v 1 sheet.jpg
