# hfb.sh <name>: frames + mix -> HyperFrames project -> finished mp4 at -14 LUFS
cd /tmp/claude-0/s/954061900213/scratchpad/ig; n=$1; P=../hfs/p_$n; rm -rf $P; mkdir -p $P/assets; cp ../hfs/guy/*.json $P/; N=$(ls s/$n/web/frames | wc -l); D=$(python3 -c "print($N/30)")
ffmpeg -v error -y -framerate 30 -i s/$n/web/frames/%04d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 14 -preset veryfast -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv $P/assets/story.mp4
cp s/$n/mix.wav $P/assets/mix.wav
sed -e '/id="ending"/d' -e "s/data-duration=\"[0-9.]*\"/data-duration=\"$D\"/g" ../hfs/r1/index.html > $P/index.html
cd $P; bash ../../hf.sh render --output ../../ig/out/$n-raw.mp4 --fps 30 --quality high --workers 4 --no-low-memory-mode > r.log 2>&1; cd ../../ig
L(){ ffmpeg -hide_banner -i "$1" -vn -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}'; }
g=$(python3 -c "print(-13.9-($(L out/$n-raw.mp4)))"); ffmpeg -v error -y -i out/$n-raw.mp4 -vn -af "volume=${g}dB,alimiter=limit=.8:level=0" -ar 48000 out/$n.wav; g=$(python3 -c "print(-14-($(L out/$n.wav)))")
ffmpeg -v error -y -i out/$n-raw.mp4 -i out/$n.wav -map 0:v -map 1:a -c:v copy -af "volume=${g}dB,alimiter=limit=.84:level=0" -c:a aac -b:a 192k -movflags +faststart out/$n.mp4; rm out/$n-raw.mp4
echo "$n $(ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 out/$n.mp4 | tr '\n' ' ') frames=$N"; bash qc.sh out/$n.mp4; ffmpeg -v error -y -i out/$n.mp4 -vf "select='not(mod(n,12))',scale=130:-2,tile=14x3:padding=3" -frames:v 1 -update 1 out/$n.jpg
