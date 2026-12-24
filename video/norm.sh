#!/bin/bash
# norm.sh in.mp3 out.wav : 앞뒤 무음 제거, 1.08배속, 평균 -16.5dB로 맞춤
# 주의(12/18): 앞 무음 제거가 첫 낱말을 잘라먹은 적이 있다("열나흘째"). 받아쓰기에서 첫 낱말이 빠지면 앞 무음 제거 없이 다시 만든다.
t=$(mktemp --suffix=.wav)
ffmpeg -y -loglevel error -i "$1" -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,atempo=1.08" -ar 44100 -ac 1 "$t"
m=$(ffmpeg -i "$t" -af volumedetect -f null - 2>&1 | grep -o "mean_volume: [-0-9.]*" | cut -d' ' -f2)
g=$(python3 -c "print(round(-16.5-($m),2))")
ffmpeg -y -loglevel error -i "$t" -af "volume=${g}dB,alimiter=limit=0.89" -ar 44100 -ac 1 "$2"; rm -f "$t"

# 주의(12/24): 앞 무음 제거가 첫 단어를 자르는 일이 반복됨(12/18, 12/23 q4, 12/24 r5). 받아쓰기 첫 단어가 빠지면 areverse,silenceremove,areverse(끝만)로 다시 처리할 것.
