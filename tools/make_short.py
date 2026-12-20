import subprocess,re
# Companion Short builder (M-064). Edit the paths and SEG, put clean480.mp4 (concat of the V1 chunks) and the font next to it, then: python make_short.py
FF='ffmpeg'
MAIN='EXPORTED_LONG_VIDEO.mp4'  # sound source
C01='FIRST_CHUNK.mp4'  # picture for spans before 100 s
SEG=[(0.0,8.02),(488.08,497.98),(512.80,533.85),(546.74,548.20),(570.92,581.30),(589.68,634.05)]
def ts(x):h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h}:{m:02d}:{s:05.2f}'
srt=open('VO_LOCKED.srt',encoding='utf-8').read().strip().split('\n\n')
def sec(t):h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s.replace(',','.'))
E=[]
for b in srt:
  l=b.split('\n');a,z=[sec(x.strip()) for x in l[1].split('-->')];E.append((a,z,' '.join(l[2:]).strip()))
ev=[];o=0
for a,b in SEG:
  for s,e,t in E:
    if a-0.05<=s<b-0.1: ev.append((o+s-a,o+min(e,b)-a,t))
  o+=b-a
TOT=o
for i in range(len(ev)-1):  # hold each caption until the next one (no flicker)
  s,e,t=ev[i];n=ev[i+1][0]
  if n-e<0.6: ev[i]=(s,n,t)
ass='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Montserrat,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,5,3,8,60,60,1345,1
Style: Title,Montserrat,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,5,2,8,50,50,430,1
Style: Red,Montserrat,70,&H002A2AE6,&H002A2AE6,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,5,2,8,50,50,515,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
for s,e,t in ev: ass+=f'Dialogue: 1,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\fad(60,0)}}{t}\n'
open('caps.ass','w',encoding='utf-8').write(ass)
fc=[];vi=[];ai=[]
for i,(a,b) in enumerate(SEG):
  src,off=('0',0) if a<100 else ('1',480)
  fc.append(f'[{src}:v]trim={a-off:.3f}:{b-off:.3f},setpts=PTS-STARTPTS,fps=30[v{i}]')
  fc.append(f'[2:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b-a-0.06:.3f}:d=0.06[a{i}]')
  vi.append(f'[v{i}]');ai.append(f'[a{i}]')
n=len(SEG)
fc.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[cv]')
fc.append(''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1[ca]')
fc.append('[cv]split[c1][c2]')
fc.append('[c1]scale=3414:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.22:saturation=0.8,setsar=1[bg]')
fc.append('[c2]scale=1080:608,setsar=1[fg]')
fc.append('[bg][fg]overlay=0:656[y];[y]subtitles=caps.ass:fontsdir=.,setsar=1,format=yuv420p[ov]')
cmd=[FF,'-y','-loglevel','error','-i',C01,'-i','clean480.mp4','-i',MAIN,'-filter_complex',';'.join(fc),'-map','[ov]','-map','[ca]','-c:v','libx264','-preset','medium','-crf','17','-r','30','-c:a','aac','-b:a','256k','-movflags','+faststart','short.mp4']
subprocess.run(cmd,check=True);print('total',round(TOT,2),'captions',len(ev))
