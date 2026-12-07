#!/usr/bin/env python3
"""pick_shots.py slug 'rawfile|caption' ... -> img/<slug>/NN.webp, prints JSON for data file"""
import sys, subprocess, os, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
slug = sys.argv[1]; out = []
for i, arg in enumerate(sys.argv[2:]):
    f, cap = arg.split('|', 1)
    src = f'img/{slug}/raw/{f}'; dst = f'img/{slug}/shot-{i+1}.webp'
    w = int(re.search(r'pixelWidth: (\d+)', subprocess.run(['sips','-g','pixelWidth',src],capture_output=True,text=True).stdout).group(1))
    cmd = ['cwebp','-quiet','-q','82'] + (['-resize','1600','0'] if w > 1600 else []) + [src,'-o',dst]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:  # fallback via sips->png
        tmp = f'/private/tmp/claude-501/_ps.png'; subprocess.run(['sips','-s','format','png',src,'--out',tmp],capture_output=True)
        subprocess.run(cmd[:-3] + [tmp,'-o',dst], check=True)
    out.append({'src': dst, 'cap': cap})
print(json.dumps(out))
