# Filming request: a flight over bus line 189 (27 Dec 2026)

For the video that goes out Mon 4 Jan. Yonatan picked "Glide over your real 3D map" on 27 Dec.
Film only. Don't edit the map's code, commit, push or publish. Don't stop or restart the local server; other sessions work in this folder. Use a separate filming browser, as for glow-clips.

## Picture
- Day replay of 15 Dec 2026, clock FROZEN at 07:30:00 for the whole clip. Solid 3D map (side 0, the everyday angle, no turning), "Up close" look, so the real buses are drawn. Real replay data only.
- Camera: follow camera-189.json (next to this file) frame by frame (322 frames, 30 fps, 10.7 s): the middle of the picture (lat, lon) and the picture's width in metres. It pauses, drifting slowly, at three groups of buses and flies between them, pulling out to 2,800 m. Before frame 1 add 1 second still, after the last frame 1 second still.
- Load every map square before each frame is taken, so nothing pops in or goes blurry in the fast parts.
- 1080x1920 and 1080x1350, mp4, no sound, best quality. Same width in metres for both sizes.
- Hide all panels, buttons, search and top bar, and hide the clock (we draw our own). Hide town and street names too, if there is a simple way. Keep the map credit small in a bottom corner.
- Do not add highlights or change bus colours: we draw the 189 markers on top.

## Also needed: fly-189.json
For every frame of each size, the place in PIXELS of every line 189 bus of route id 9813 (Holon to north Tel Aviv) as the replay draws it at 07:30, with its vehicle number. There should be about 9: one near the start, three in Holon, three near HaMasger St, two on Shitrit St. If the replay shows them somewhere else, film anyway and say what you see. This file is what lets us pin the markers, so check it on three frames.

## Test first
Film frames 0, 60, 135, 195 and 300 as stills and look at them: the group should be in the middle at 0, 135 and 300.
Save to fly-clips in the TLV airport folder with a short notes.txt.
