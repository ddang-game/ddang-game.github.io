#!/bin/bash
# norm3.sh in.mp3 out.wav : 앞은 자르지 않고 끝 무음만 제거, 1.08배속, 평균 -16.5dB (첫 음절이 약한 문장용: "일등…", 짧은 문장. norm2도 "일"을 자르거나 짧은 문장을 통째로 지운 적 있음)
t=$(mktemp --suffix=.wav)
ffmpeg -y -loglevel error -i "$1" -af "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,atempo=1.08" -ar 44100 -ac 1 "$t"
m=$(ffmpeg -i "$t" -af volumedetect -f null - 2>&1 | grep -o "mean_volume: [-0-9.]*" | cut -d' ' -f2)
g=$(python3 -c "print(round(-16.5-($m),2))")
ffmpeg -y -loglevel error -i "$t" -af "volume=${g}dB,alimiter=limit=0.89" -ar 44100 -ac 1 "$2"; rm -f "$t"
