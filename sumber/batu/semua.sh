#!/bin/bash
cd /home/claude/batu
for m in studio senter; do for t in 4 0 3 1 2; do for b in bacan spiritus wonogiri raflesia; do
 f=hasil/$b-$t-$m.png; [ -s $f ] || nice -n 12 /tmp/bl/bin/python batu.py $b $t $m 720 44 $f >/dev/null 2>&1
done; done; done
for b in bacan spiritus wonogiri raflesia; do nice -n 12 /tmp/bl/bin/python batu.py $b 4 studio 440 22 putar/$b-%02d.png >/dev/null 2>&1; done
echo selesai > hasil/SELESAI
