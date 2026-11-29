import json, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
D = os.path.expanduser("~/code/canary/docs/demo"); C = D+"/clips"; V = D+"/voice"
S = os.path.dirname(os.path.abspath(__file__)); W = S+"/build"; os.makedirs(W, exist_ok=True)
OFF = 0.2  # voice starts 0.2 s into each section
ENC = ["-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-r","30",
       "-c:a","aac","-b:a","192k","-ar","48000","-ac","2"]

# ---- end card: site logo cropped from footage on the site's grey, plus links
subprocess.run(["ffmpeg","-v","error","-y","-ss","2","-i",C+"/1_hook.mp4","-frames:v","1",W+"/frame.png"],check=True)
fr = Image.open(W+"/frame.png").convert("RGB"); bg = fr.getpixel((1700,200))
logo = fr.crop((600,360,1280,680))
card = Image.new("RGB",(1920,1080),bg); card.paste(logo,(620,170))
def font(sz, bold=False):
    for p in ["/System/Library/Fonts/Menlo.ttc","/System/Library/Fonts/SFNSMono.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz, index=1 if bold else 0)
    return ImageFont.load_default()
d = ImageDraw.Draw(card); navy=(27,30,58)
for y,txt,f in [(600,"canarybank.streamlit.app",font(64,True)),(700,"github.com/vfabuluje/Canary",font(44)),
                (820,"Research tool, not financial advice.",font(30))]:
    w = d.textlength(txt,font=f); d.text(((1920-w)/2,y),txt,fill=navy,font=f)
card.save(W+"/endcard.png")

# ---- sections: parts are (clip, start, end, speed, mode)
secs = [
 ("Hook",                        [("1_hook",1.8,21.0,1,"")], None),
 ("What canary is",              [("2_search",4.5,32.466,1,"")], None),
 ("The result and the honest miss",[("3a_watchlist",11.0,23.1,1,""),("3b_4_svb_2023",8.0,20.5,12.5/9.4,"")], None),
 ("Why it missed",               [("3b_4_svb_2023",20.5,41.3,1,"")], 23.4),
 ("The ai agents",               [("5a_agents_report",7.0,43.8,2,""),("5b_ask_canary",8.0,19.0,2,""),("5b_ask_canary",36.0,43.0,1,"zoom")], None),
 ("Close",                       [("6_close",12.5,22.8,1,""),("END",0,6.6,1,"")], None),
]
outs=[]; t0=0; starts=[]
for i,(voice,parts,pad) in enumerate(secs):
    inputs=[]; fc=[]; labels=[]
    for j,(clip,a,b,sp,mode) in enumerate(parts):
        if clip=="END":
            inputs += ["-loop","1","-framerate","30","-t",str(b),"-i",W+"/endcard.png"]
            fc.append(f"[{j}:v]scale=1920:1080,setsar=1,fps=30,format=yuv420p[v{j}]")
        else:
            inputs += ["-ss",str(a),"-to",str(b),"-i",f"{C}/{clip}.mp4"]
            f = f"[{j}:v]setpts=(PTS-STARTPTS)/{sp},fps=30,setsar=1"
            if mode=="zoom":
                f += f",split[bg{j}][fg{j}];[bg{j}]eq=brightness=-0.12,boxblur=8[bb{j}];[fg{j}]crop=516:760:0:240,scale=734:1080[zz{j}];[bb{j}][zz{j}]overlay=60:0"
            fc.append(f+f",format=yuv420p[v{j}]")
        labels.append(f"[v{j}]")
    k=len(parts)
    vchain = "".join(labels)+f"concat=n={k}:v=1:a=0"
    if pad: vchain += f",tpad=stop_mode=clone:stop_duration=10,trim=duration={pad}"
    fc.append(vchain+"[v]")
    vi=k; inputs += ["-i",f"{V}/{voice}.m4a"]
    fc.append(f"[{vi}:a]aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11,adelay={int(OFF*1000)}:all=1,apad[a]")
    out=f"{W}/s{i+1}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]","-shortest",*ENC,out],check=True)
    dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out],capture_output=True,text=True).stdout)
    starts.append(t0); t0+=dur; outs.append(out); print(f"s{i+1} {voice}: {dur:.2f}s")
open(W+"/list.txt","w").write("".join(f"file '{o}'\n" for o in outs))
final=D+"/canary-demo.mp4"
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",W+"/list.txt","-c","copy","-movflags","+faststart",final],check=True)
print("total", round(t0,2))

# ---- captions from word timings, with transcription fixes
fix = {"rings":"ranks","bill":"built","SVP's":"SVB's","S-V-B":"SVB","S-V-B.":"SVB.","DBT,":"dbt,","DBT":"dbt","check":"checked","its":"its"}
words=json.load(open(S+"/words.json")); cues=[]
for (voice,_,_),st in zip(secs,starts):
    ws=[(w.strip(),a+st+OFF,b+st+OFF) for w,a,b in words[voice+".m4a"]]
    # whisper splits "S-V-B" and "canarybank.streamlit.app" into pieces; glue them back
    glued=[]
    for w,a,b in ws:
        if glued and w[:1] in "-." and w not in ("-",): glued[-1]=(glued[-1][0]+w,glued[-1][1],b)
        else: glued.append((w,a,b))
    ws=[(fix.get(w,w),a,b) for w,a,b in glued]
    # "Behind its pipeline" -> "Behind it is a pipeline" (what the script says)
    for n in range(len(ws)-1):
        if ws[n][0]=="Behind" and ws[n+1][0]=="its": ws[n+1]=("it's a",*ws[n+1][1:])
    cur=[]
    for w in ws:
        cur.append(w); txt=" ".join(x[0] for x in cur)
        if len(txt)>=34 or w[0][-1] in ".?!" and len(txt)>12:
            cues.append(cur); cur=[]
    if cur: cues.append(cur)
def ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h:02}:{m:02}:{int(s):02},{int(round((s%1)*1000)):03}".replace(",1000",",999")
TEXT_FIX=[("March, 2023","March 2023"),("a day faster","a day, faster"),("for me, a model","for me: a model")]
with open(D+"/canary-demo.srt","w") as f:
    for n,c in enumerate(cues):
        end=c[-1][2]+0.3
        if n+1<len(cues): end=min(end,cues[n+1][0][1]-0.02)
        txt=' '.join(x[0] for x in c)
        for a,b in TEXT_FIX: txt=txt.replace(a,b)
        f.write(f"{n+1}\n{ts(c[0][1])} --> {ts(end)}\n{txt}\n\n")
print(len(cues),"captions")
