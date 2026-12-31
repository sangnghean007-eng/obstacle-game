cd /tmp/c3; rm -rf f$1; python3 canh$1.py anh 0 >/dev/null; for i in 0 1 2; do python3 canh$1.py $i/3 & done; wait
ffmpeg -y -v error -framerate 24 -i f$1/%04d.png -ss $2 -t $3 -i /mnt/project-files/mu-sunderland/sau-tran/lam-lai/phan-1/phac-phan-1-ban-2.mp4 -map 0:v -map 1:a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k $1.mp4; ls f$1 | wc -l
