#!/bin/bash
# norm2.sh in.mp3 out.wav : 앞은 -60dB 기준으로만 살짝, 끝은 -45dB로 무음 제거, 1.08배속, 평균 -16.5dB (12/25부터 norm.sh 대신 사용: 첫 단어 잘림 방지)
t=$(mktemp --suffix=.wav)
ffmpeg -y -loglevel error -i "$1" -af "silenceremove=start_periods=1:start_threshold=-60dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,atempo=1.08" -ar 44100 -ac 1 "$t"
m=$(ffmpeg -i "$t" -af volumedetect -f null - 2>&1 | grep -o "mean_volume: [-0-9.]*" | cut -d' ' -f2)
g=$(python3 -c "print(round(-16.5-($m),2))")
ffmpeg -y -loglevel error -i "$t" -af "volume=${g}dB,alimiter=limit=0.89" -ar 44100 -ac 1 "$2"; rm -f "$t"
