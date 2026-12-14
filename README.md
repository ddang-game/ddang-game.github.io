# 땅따먹기 영상 도구 (tools 가지)

지도 사이트와 상관없는 보관용 가지. 영상 작업 공간(Higgsfield sandbox)이 지워졌을 때 여기서 다시 받는다.

## 다시 세우는 법 (sandbox 안에서)
```
R=https://raw.githubusercontent.com/ddang-game/ddang-game.github.io/tools
mkdir -p ~/land/kit ~/land/fonts ~/land/dNN/audio
curl -sfL -o ~/land/kit/kit.py $R/video/kit.py; curl -sfL -o ~/land/kit/norm.sh $R/video/norm.sh
curl -sfL -o ~/land/dNN/dNN.py $R/video/d11.py; curl -sfL -o ~/land/dNN/build.sh $R/video/build.sh
cd ~/land/fonts
for w in Bold Black Medium; do curl -sfL -o NotoSansCJKkr-$w.otf https://github.com/notofonts/noto-cjk/raw/main/Sans/OTF/Korean/NotoSansCJKkr-$w.otf; done
curl -sfL -o Jua.ttf https://github.com/google/fonts/raw/main/ofl/jua/Jua-Regular.ttf
```
- `video/kit.py`: 공통 그리기 도구(칸 좌표는 0부터). `video/d11.py`: 11일차 영상 = 다음 날 영상의 틀. `video/build.sh`: 음성 배치, 장면 렌더, 합치기, 확인용 캡처, 올리기.
- 날마다 바꾸는 것: cur.json/prev.json(그날·전날 state.json 커밋), 장면 2~4, CAPS, build.sh의 음성 목록과 times.json.
- 음성: text2speech_v2, variant elevenlabs, voice_id d0374db1-44b9-4f05-939e-0a9ae9dbbe6a (preset). 받은 뒤 norm.sh, faster-whisper로 확인.

## 다시 쓰는 고정 음성 (norm.sh 거치기 전 원본)
기본 주소 https://d8j0ntlcm91z4.cloudfront.net/user_3AuxAOiMnXnKtvOhaSFwKdXWarC/
- 첫 장면 "땅따먹기 할 사람? 처음 온 사람은…" (s0b 1.15): hf_20261214_115913_b46c0504-9dcd-4466-8eeb-2368260538eb.mp3
- 끝 장면 "땅이 있는 사람은 1부터 10까지 적어줘! 그리고 팔로우해야…" (s5b 2.55): hf_20261214_120149_a6dcc861-914c-46e6-98c0-5dbbe0c484f8.mp3
- "오늘 방향은 왼쪽이야! 이번에는 운영자가 정했어." (s4b 1.73): hf_20261214_115913_adef6f1a-6f8c-4ac5-9d1f-2aac0062643f.mp3
- "오늘 방향은 오른쪽이야": hf_20261206_092719_d7a1de50-a267-4291-9689-a250881ae2ef.mp3
- "오늘 방향은 위쪽이야": hf_20261205_092725_2286c24b-a4d5-4293-a40b-9a4043b10a1e.mp3
- "오늘 방향은 왼쪽이야": hf_20261207_103651_dfcc4967-da19-4d01-a2ad-586e9386dddb.mp3

## profile/
표지(`day_cover.py 일차 방향`), 패치 카드(`badge_art.card(None, 키, 단계, 일차)`), 하이라이트, 아이디어 게시글 그림. Jua.ttf와 Noto Sans CJK가 필요하다.
