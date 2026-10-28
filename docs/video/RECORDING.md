# Recording the Round 2 video

Everything needed to record is in this folder. **Record from the animated deck, `deck/present.html`** (20 slides in a browser; the same deck is published privately at https://claude.ai/artifact/NiRGERfySSixWtXXLPetSF). `slides.pdf` and `slides/01.png` to `20.png` are the static fallback with the same 20 slides in the same order. The words are in `VIDEO_SCRIPT.md` (printable copy: `VIDEO_SCRIPT.pdf`); each passage starts with a **[SLIDE n]** cue. The video describes Skills v5.4 (tag `round2-final`).

- **Part 1: Kshitij**, slides 1 to 11, about 5.5 minutes including the 30 s replay clip.
- **Part 2: Rutvi**, slides 12 to 20, about 3.9 minutes.
- **Stitched:** Part 1 then Part 2, about 9.4 minutes; the limit is 10 minutes.

**Deck controls:** → / Space / Page Down next, ← / Page Up back, Home and End; **F** full screen (the control bar hides itself; **H** toggles it by hand); **N** speaker note for the slide (the opening line and who speaks; keep it off while recording; it closes on entering full screen). Each slide has its own link, `present.html#s1` to `#s20`. Slides build in as they appear: wait about two seconds after advancing before you start the next passage, so the build finishes on camera.

## Slide-to-script map

Advance to the slide when you reach the words in the right-hand column.

| Slide | Who | Shown from |
| --- | --- | --- |
| 1 Title | Kshitij | "Hi, I'm Kshitij, and together with Rutvi …" (local run scores: 65.66, 76.88 and 72.96, mean 71.83) |
| 2 Q1 heading | Kshitij | "So, question one …" |
| 3 Start from the scoring | Kshitij | "We started with how the game is scored …" |
| 4 Four Skills | Kshitij | "Then we looked at what the agent actually has to decide …" |
| 5 Numbered procedure | Kshitij | "Each Skill is a short numbered procedure …" (real event-choice text; stays up for the window and Boundary sentences) |
| 6 Q2 heading | Kshitij | "Question two …" |
| 7 Decided late | Kshitij | "The big one came from our Round 1 runs …" |
| 8 Three tries | Kshitij | "Getting the agent to actually use it took three tries …" (real git diff of 15f8be2) |
| 9 Replay: watch the note | Kshitij | "Here are the real notes …", then the replay clip (`make replay`, v5.4-A, months 3 to 6, about 30 s, event and option text cropped or blurred) |
| 10 Tried and dropped | Kshitij | "We tried more than we kept …" |
| 11 Judged on the average | Kshitij | "We only kept a change when the average …" (stays up for the hand-off line) |
| 12 Q3 heading | Rutvi | "Hi, I'm Rutvi, also from PHP Security …" |
| 13 Every call carries the history | Rutvi | "One thing you notice quickly on this platform …" (real token chart) |
| 14 A script fixes the wrong moment | Rutvi | "We did try a script …" |
| 15 Q4 heading | Rutvi | "Question four …" |
| 16 Options by kind | Rutvi | "Nothing in the Skills knows a specific event …" (real cue-table row) |
| 17 Window from the run | Rutvi | "The window works the same way …" |
| 18 Q5 heading | Rutvi | "And the last question …" |
| 19 Followed and dropped | Rutvi | "The clearest lesson this round …" |
| 20 Close | Rutvi | "That's our Round 2 agent …" |

## OBS setup (Fedora)

OBS is installed (`obs-studio` from the Fedora repositories). On another machine: `sudo dnf install obs-studio`.

1. **Video settings:** Settings → Video: Base (canvas) 1920x1080, Output (scaled) 1920x1080, Common FPS 30.
2. **Output settings:** Settings → Output → Output Mode: Simple. Recording Format: **mkv** (survives a crash; remux to mp4 afterwards). Recording Quality: High Quality, Medium File Size. Encoder: hardware (VAAPI) if listed, otherwise Software (x264). Audio bitrate 160.
3. **Audio:** Settings → Audio → Mic/Auxiliary Audio: your microphone. In the mixer, right-click the mic → Filters → add **Noise Suppression** (RNNoise). Speak normally and keep the meter in the yellow, never red.
4. **Slides:** open the deck in Chrome or Firefox: `xdg-open ~/TechArena-wt/round2-package/docs/video/deck/present.html` (or `google-chrome --app=file://$HOME/TechArena-wt/round2-package/docs/video/deck/present.html` for a window without tabs), then press **F** for full screen. Fonts load from Google Fonts, so be online once before recording. Fallback without a browser: `evince --presentation docs/video/slides.pdf`.
5. **Screen source:** Sources → + → **Screen Capture (PipeWire)** (Fedora uses Wayland). Pick the monitor showing the slides. Right-click → Transform → Fit to screen.
6. **Webcam source:** Sources → + → **Video Capture Device (V4L2)**, choose the camera, resolution 1280x720 or higher. Place it above the screen source in the list.
7. **Webcam overlay, bottom-left:** right-click the webcam → Transform → Edit Transform. Position x **20**, y **820**; Bounding Box Type "Scale to inner bounds", Bounding Box Size **420 x 240**. The deck and the PDF slides keep the area x 0 to 460, y 800 to 1080 empty for it. Optional: Filters → Crop/Pad to frame your face.
8. **Test:** record 15 seconds, play it back, and check that the slide text is sharp, the camera doesn't cover anything, and audio is clear and in sync.

## Recording

1. Close notifications (Fedora: Do Not Disturb in the top bar) and other windows.
2. Show slide 1 (Kshitij, `present.html#s1`) or slide 12 (Rutvi, `present.html#s12`) in full screen before pressing Start Recording, and wait two seconds before speaking.
3. Read your part of `VIDEO_SCRIPT.md`; change slides at the cues above. Let each slide's build finish (about two seconds) before the next passage; the pause also makes cutting easy. For the replay clip on slide 9, see `VIDEO_SCRIPT.md`.
4. Wait two seconds after the last line, then Stop Recording.
5. File → Remux Recordings → select the .mkv → Remux; this gives an .mp4 next to it.
6. Name the files `part1.mp4` (Kshitij) and `part2.mp4` (Rutvi) and put both in one folder.

## Stitch, check and add to the submission

```bash
cd /path/to/folder/with/the/two/parts
# join Part 1 then Part 2 (re-encodes, so the parts can come from different machines)
ffmpeg -i part1.mp4 -i part2.mp4 \
  -filter_complex "[0:v]scale=1920:1080,fps=30,setsar=1[v0];[1:v]scale=1920:1080,fps=30,setsar=1[v1];[v0][0:a][v1][1:a]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart \
  presentation.mp4
# must be under 600 seconds
ffprobe -v error -show_entries format=duration -of csv=p=0 presentation.mp4
```

Watch the result once from start to end: both parts present, Part 1 first, audio clear, slides readable, no camera over any text.

Then, in the Round 2 package worktree (`~/TechArena-wt/round2-package`, branch `round2-package`):

1. Copy it into the submission: `cp presentation.mp4 ~/TechArena-wt/round2-package/solution/presentation.mp4`.
2. Check that the Skills are unchanged: `cd ~/TechArena-wt/round2-package && git diff --stat round2-final -- solution/skills` must print nothing.
3. Validate: `cd ~/TechArena/vendor/techarena-career-sim && uv run python -m career_sim_runner validate --submission /home/kxitiz/TechArena-wt/round2-package/solution` must print `overall_ok=True`.
4. Zip, unzip-check, and upload before the Round 2 deadline.

## Editing the slides

**Animated deck:** edit `deck/index.html` (this is the file published as the artifact), then regenerate the local copy and scan:

```bash
cd ~/TechArena-wt/round2-package/docs/video/deck
python3 -c "s=open('index.html').read(); open('present.html','w').write('<!doctype html>\n<!-- Generated from index.html for local recording; regenerate after editing index.html (see RECORDING.md). -->\n<html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\"><style>body{margin:0}[hidden]{display:none!important}</style></head><body>\n'+s+'\n</body></html>\n')"
```

**Static PDF slides:** the slide text is in `source/slides.py` and the layout in `source/build.py`. After an edit:

```bash
cd ~/TechArena
python3 docs/video/source/build.py           # all slides, or e.g. "build.py 7 11" for some
python3 tools/devtext_scan.py docs/video     # must say clean
```

`build.py` renders each slide with headless Chrome and checks it in the browser for overflow, clipped text, text below 28 px and anything inside the webcam area; it exits non-zero on a problem. Content rules: no event titles, story or option text, or quotes from game logs; no game-internal values (stat limits, effect sizes, thresholds, months of specific events). Our own aggregate results are allowed, labelled as development results. The real panels (Skill text, the git diff, agent notes, charts) are re-rendered from real files and logs; the chart data and its source are in `source/assets/data.json`, with agent notes masked (stat values ▒, story reasons ⋯).
