# Recording the Round 1 video

Everything needed to record is in this folder: `slides.pdf` (20 slides, page with the arrow keys), `slides/01.png` to `20.png`, and this guide. The words are in `../../VIDEO_SCRIPT.md`; each passage starts with a **[SLIDE n]** cue. The video describes Skills v4.1 (tag `round1`).

- **Part 1: Kshitij**, slides 1 to 11, about 4.7 minutes.
- **Part 2: Rutvi**, slides 12 to 20, about 3.7 minutes.
- **Stitched:** Part 1 then Part 2, about 8.4 minutes of speech; the limit is 10 minutes.

## Slide-to-script map

Advance to the slide when you reach the words in the right-hand column.

| Slide | Who | Shown from |
| --- | --- | --- |
| 1 Title | Kshitij | "Hi, I'm Kshitij from team PHP Security …" |
| 2 Q1 heading | Kshitij | "First, how we designed the Skills." |
| 3 Priority order | Kshitij | "We started from the scoring, not from the story …" |
| 4 Four Skills | Kshitij | "Then we looked at what the agent actually decides …" (stays up for "That gave us the split into four Skills …") |
| 5 Numbered procedure | Kshitij | "Each decision Skill is a short numbered procedure …" |
| 6 Q2 heading | Kshitij | "Logs drove every change." |
| 7 Before and after | Kshitij | "Before spending credit, a rule-based bot …" (stays up for the cheaper-model paragraph and "The paid runs taught us four more things.") |
| 8 Mid-run stop | Kshitij | "First, the agent sometimes stopped …" |
| 9 First promotion | Kshitij | "Second, the same Skills scored very differently …" |
| 10 Tested theories | Kshitij | "Third, we suspected our own rules …" |
| 11 Tokens | Kshitij | "Fourth, tokens …" (stays up for the hand-off line) |
| 12 Q3 heading | Rutvi | "Hi, I'm Rutvi, also from team PHP Security …" |
| 13 Reference file | Rutvi | "The agent's state is a handful of numbers …" |
| 14 Script prototype | Rutvi | "We still built a script prototype …" (stays up for "We also kept effect numbers out of the Skills …") |
| 15 Q4 heading | Rutvi | "Next, how general and robust the Skills are." |
| 16 Options by kind | Rutvi | "Nothing in the Skills recognises a specific event …" (stays up for "Numbers come from the run itself …") |
| 17 The note | Rutvi | "For robustness, the agent's note carries its whole state …" |
| 18 Q5 heading | Rutvi | "Finally, what we learned about agents and Skills." |
| 19 Add / fall short | Rutvi | "Skills gave the agent what it doesn't have by default …" (stays up to "… held up on the average.") |
| 20 Close | Rutvi | "Thanks for watching …" |

## OBS setup (Fedora)

OBS is installed (`obs-studio` from the Fedora repositories). On another machine: `sudo dnf install obs-studio`.

1. **Video settings:** Settings → Video: Base (canvas) 1920x1080, Output (scaled) 1920x1080, Common FPS 30.
2. **Output settings:** Settings → Output → Output Mode: Simple. Recording Format: **mkv** (survives a crash; remux to mp4 afterwards). Recording Quality: High Quality, Medium File Size. Encoder: hardware (VAAPI) if listed, otherwise Software (x264). Audio bitrate 160.
3. **Audio:** Settings → Audio → Mic/Auxiliary Audio: your microphone. In the mixer, right-click the mic → Filters → add **Noise Suppression** (RNNoise). Speak normally and keep the meter in the yellow, never red.
4. **Slides:** open the deck full screen. `evince --presentation docs/video/slides.pdf` (arrow keys or Page Down to advance, Esc to leave). Okular: open `slides.pdf`, then View → Presentation (Ctrl+Shift+P).
5. **Screen source:** Sources → + → **Screen Capture (PipeWire)** (Fedora uses Wayland). Pick the monitor showing the slides. Right-click → Transform → Fit to screen.
6. **Webcam source:** Sources → + → **Video Capture Device (V4L2)**, choose the camera, resolution 1280x720 or higher. Place it above the screen source in the list.
7. **Webcam overlay, bottom-left:** right-click the webcam → Transform → Edit Transform. Position x **20**, y **820**; Bounding Box Type "Scale to inner bounds", Bounding Box Size **420 x 240**. The slides keep the area x 0 to 460, y 800 to 1080 empty for it. Optional: Filters → Crop/Pad to frame your face.
8. **Test:** record 15 seconds, play it back, and check that the slide text is sharp, the camera doesn't cover anything, and audio is clear and in sync.

## Recording

1. Close notifications (Fedora: Do Not Disturb in the top bar) and other windows.
2. Show slide 1 (Kshitij) or slide 12 (Rutvi) before pressing Start Recording, and wait two seconds before speaking.
3. Read your part of `VIDEO_SCRIPT.md`; change slides at the cues above. A small pause before each new slide makes cutting easy.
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

Then follow the Round 1 checklist in `MORNING.md`:

1. Copy it into the submission: `cp presentation.mp4 ~/TechArena/solution/presentation.mp4`.
2. Check that nothing else changed: `cd ~/TechArena && git diff --stat round1 -- solution` must print nothing.
3. Validate: `cd ~/TechArena/vendor/techarena-career-sim && uv run python -m career_sim_runner validate --submission /home/kxitiz/TechArena/solution` must print `overall_ok=True`.
4. Zip, unzip-check, and upload by 22:00, as in `MORNING.md`.

## Editing the slides

The slide text is in `source/slides.py` and the layout in `source/build.py`. After an edit:

```bash
cd ~/TechArena
python3 docs/video/source/build.py           # all slides, or e.g. "build.py 7 11" for some
python3 tools/devtext_scan.py docs/video     # must say clean
```

`build.py` renders each slide with headless Chrome and checks it in the browser for overflow, clipped text, text below 28 px and anything inside the webcam area; it exits non-zero on a problem. Content rules: no event titles, story or option text, or quotes from game logs; no game-internal values (stat limits, effect sizes, thresholds, months of specific events). Our own aggregate results are allowed, labelled as development results.
