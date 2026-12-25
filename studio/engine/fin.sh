set -e; O="/home/user/YouTube AI"; N=$1
ffmpeg -v error -y -framerate 30 -i web/frames/%04d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 20 -maxrate 8500k -bufsize 17000k -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv web/v.mp4 &
L(){ ffmpeg -hide_banner -i "$1" -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}'; }
g=$(python3 -c "print(-14-($(L tts/mix.wav)))"); ffmpeg -v error -y -i tts/mix.wav -af "volume=${g}dB,alimiter=limit=.8:level=0" -ar 48000 tts/a.wav
g=$(python3 -c "print(-13.8-($(L tts/a.wav)))"); ffmpeg -v error -y -i tts/a.wav -af "volume=${g}dB,alimiter=limit=.84:level=0" -ar 48000 "$O/Audio/$N-mix.wav"
wait; ffmpeg -v error -y -i web/v.mp4 -i "$O/Audio/$N-mix.wav" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$O/Videos/$N.mp4"
cp tts/voice.wav "$O/Audio/$N-voice.wav"; cp web/frames/0008.jpg "$O/Thumbnails/$N.jpg"; P="$O/$2"; cp "$O/Videos/$N.mp4" "$P/short.mp4"; ffmpeg -v error -y -i web/frames/0008.jpg -vf scale=540:-2 "$P/poster.jpg"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 "$O/Videos/$N.mp4"; L "$O/Videos/$N.mp4"; ls -la "$O/Videos/$N.mp4"
ffmpeg -v error -y -i "$O/Videos/$N.mp4" -vf "select='not(mod(n,16))',scale=150:-2,tile=15x4:padding=3" -frames:v 1 tiles.jpg
