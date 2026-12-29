"""Pick, trim and level the best take of each sound. Usage: pick_takes.py <folder of name1.mp3, name2.mp3>"""
import subprocess, array, math, os, sys
D = sys.argv[1]
SR = 44100
def pcm(p):
    r = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    a = array.array("f"); a.frombytes(r[:len(r)//4*4]); return a
best = {}
for f in sorted(os.listdir(D)):
    if not f.endswith(".mp3"): continue
    a = pcm(os.path.join(D,f)); peak = max(map(abs,a)) or 1e-9
    rms = math.sqrt(sum(x*x for x in a)/len(a))
    loud = [i for i,x in enumerate(a) if abs(x) > peak*.06]
    lead = loud[0]/SR; end = loud[-1]/SR
    clip = sum(abs(x) > .995 for x in a)
    # how much it stands out from its own floor: peak to overall level, and how hissy (zero crossings)
    zc = sum((a[i] < 0) != (a[i-1] < 0) for i in range(1,len(a)))/len(a)
    db = lambda v: 20*math.log10(max(v,1e-9))
    score = db(peak)*.5 - (zc > .25)*20 - (clip > 50)*15 + (db(peak)-db(rms))*.4 - lead*4
    name = f[:-4].rstrip("12")
    print(f"{f:18} peak {db(peak):6.1f} rms {db(rms):6.1f} lead {lead:.2f}s end {end:.2f}s zc {zc:.2f} clip {clip}")
    if name not in best or score > best[name][0]: best[name] = (score, f, db(peak), lead, end)
os.makedirs(os.path.join(D,"out"), exist_ok=True)
for name,(sc,f,pk,lead,end) in best.items():
    if pk < -30: print("REJECT", name, "too quiet"); continue
    start = max(0, lead-.01); length = end-start+.08
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(start),"-t",str(length),"-i",os.path.join(D,f),
        "-af",f"volume={-3-pk}dB,afade=t=out:st={max(0,length-.06)}:d=0.06","-b:a","128k",os.path.join(D,"out",name+".mp3")])
    print("kept", name, "<-", f, round(length,2), "s")
