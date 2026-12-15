set -e
cd ~/land/d12
A=audio
OUT=$1; DIR=$2
cat2(){ ffmpeg -y -loglevel error -i $1 -i $2 -filter_complex "[0]apad=pad_dur=0.25[a];[a][1]concat=n=2:v=0:a=1" -ar 44100 -ac 1 $3; }
cat2 $A/dir$DIR.wav $A/f5.wav $A/dirdec.wav
i=1; for f in i4 f1 f2 f3 f4 dirdec o4b; do cp $A/$f.wav s$i.wav; i=$((i+1)); done
python3 - "$DIR" <<'PY'
import json, subprocess, sys
L=lambda f: float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','audio/%s.wav'%f]).decode())
t=json.load(open('times_base.json')); t['dir']=sys.argv[1]; t['s4b']=L('dir'+sys.argv[1])+0.25
json.dump(t, open('times.json','w'))
PY
if [ "$OUT" = preview ]; then python3 d12.py info; python3 d12.py preview; exit 0; fi
for i in 1 2 3 4 5 6 7; do python3 d12.py scene $i & done
wait
python3 - <<'PY'
import json, subprocess
info=json.loads(subprocess.check_output(['python3','d12.py','info']).decode())
for i,dur in enumerate(info['dur'],1):
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i','s%d.wav'%i,'-af','volume=-1.5dB,adelay=%d:all=1,apad'%int(info['lead']*1000),'-t','%.4f'%dur,'-ar','44100','-ac','1','p%d.wav'%i])
open('alist.txt','w').write(''.join("file 'p%d.wav'\n"%i for i in range(1,8)))
open('vlist.txt','w').write(''.join("file 'v_%d.mp4'\n"%i for i in range(1,8)))
PY
ffmpeg -y -loglevel error -f concat -safe 0 -i alist.txt -c:a pcm_s16le narr.wav
ffmpeg -y -loglevel error -f concat -safe 0 -i vlist.txt -c copy video.mp4
ffmpeg -y -loglevel error -i video.mp4 -i narr.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $OUT.part.mp4
mv $OUT.part.mp4 $OUT.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT.mp4
ts="4.0 8.5 13.0 17.5 22.0 26.5 30.5 36.5"
for t in $ts; do ffmpeg -y -loglevel error -ss $t -i $OUT.mp4 -frames:v 1 -vf scale=270:480 c_$t.jpg; done
python3 -c "
from PIL import Image
ts='$ts'.split()
c=Image.new('RGB',(270*4,480*2),'white')
for i,t in enumerate(ts): c.paste(Image.open(f'c_{t}.jpg'),((i%4)*270,(i//4)*480))
c.save('check.jpg',quality=80)"
ffmpeg -i $OUT.mp4 -af volumedetect -vn -f null - 2>&1 | grep -o "mean_volume.*"
curl -s -X PUT -H "Content-Type: video/mp4" --data-binary @$OUT.mp4 "$(cat upurl.txt)" -o up.out -w "upload %{http_code}\n"
echo DONE
