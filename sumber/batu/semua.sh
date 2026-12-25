#!/bin/bash
# Semua gambar batu: 5 tahap x 2 cahaya, lalu 13 sudut cincin untuk animasi penutup. Butuh Blender sebagai modul Python (pip install bpy).
cd "$(dirname "$0")"; mkdir -p hasil ayun; PY=${PY:-python}
for m in studio senter; do for t in 4 0 3 1 2; do for b in bacan spiritus wonogiri raflesia belimbing kecubung kalimaya pancawarna solar es; do
 f=hasil/$b-$t-$m.png; [ -s $f ] || $PY batu.py $b $t $m 720 44 $f >/dev/null 2>&1
done; done; done
for b in bacan spiritus wonogiri raflesia belimbing kecubung kalimaya pancawarna solar es; do $PY batu.py $b 4 studio 440 22 ayun/$b-%02d.png -10,-5,0,5,10,15,20,25,30,35,40,45,50 >/dev/null 2>&1; done
