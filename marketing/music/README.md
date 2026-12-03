# Muziek voor de GEO Index-video's

`geo-index-theme.mp3` is de muziek voor alle volgende video's van de B2B GEO Index (sectorvideo's en uitslagvideo, NL en EN). Aangeleverd door Ben op 3 december 2026.

- Lengte 60 seconden, stereo, 48 kHz. Luidheid -14,5 LUFS, piek -2,6 dBFS.
- Begint zacht en is na ongeveer 2 seconden op volume. Dat past bij de openingsscène van 2,5 seconden.

Gebruik bij het renderen:

```bash
# eenmalig omzetten en op -14 LUFS zetten (zelfde niveau als de vorige muziek)
ffmpeg -y -i marketing/music/geo-index-theme.mp3 -map 0:a -af loudnorm=I=-14:TP=-1.5:LRA=7 -ar 48000 -ac 2 m.wav
# sectorvideo's: render_any.js knipt op de videolengte en zet 1,5 s fade-out aan het eind
node render_any.js jobs_sector.json "s0:2.5,s1:5.5,s4:5.5,s5:5.5,s6:6:last" m.wav out
# uitslagvideo: 36,5 s met fade-out, als m4a voor render_dec.js
ffmpeg -y -i m.wav -t 36.5 -af afade=t=out:st=35:d=1.5 -c:a aac -b:a 160k music_launch2.m4a
```

Zakelijk gebruik mag alleen met een download uit een betaald Suno-plan (Pro of Premier).
