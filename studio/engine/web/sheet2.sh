rm -rf sheet
T=(0,1.35,2.3,4.5 6.2,14.0,14.9,15.6 16.4,19.4,20.6,21.8 23.1,24.0,30.0,31.2)
for i in 0 1 2 3; do node render.js s ${T[$i]} & done; wait
ffmpeg -v error -y -pattern_type glob -i 'sheet/*.jpg' -vf scale=290:516,tile=8x2:padding=6 -frames:v 1 sheet.jpg
