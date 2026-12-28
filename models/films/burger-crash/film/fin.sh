cd ~/w; o=pg/burger-crash.mp4
ffmpeg -v error -y -framerate 24 -i fr/%05d.jpg -i mix.wav -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=0.5,fade=t=out:st=65.45:d=0.4,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v];[1:a]volume=-1.5dB,afade=t=out:st=65.4:d=0.45[a]" -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 20 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 224k -movflags +faststart -t 65.875 $o
ls -l $o; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 $o
