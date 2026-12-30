# HyperFrames effects

Adds scene swipes, flying letters and hits on top of our own 3D footage. Free (Apache 2.0), version 0.10.82, no account.

1. In a work folder: `npm init -y && npm i hyperframes@0.10.82 gsap@3.15.0`, then `npx hyperframes init clip --non-interactive`.
2. Set `HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium`.
3. Render the Short's frames without words. `render-clean.js` swaps `txt`, `pill`, `mphBox` and `finish` for empty versions. Its story path and frame count (180) are fixed for the test, so change them. Arguments: worker number, number of workers, work folder.
4. Cut the frames into one MP4 per scene that gets a swipe. Freeze 4 extra frames at each joined end, so both scenes overlap for 8 frames centered on the cut.
5. Copy `example.html` to `clip/index.html`, put media, fonts and `gsap.min.js` in `clip/assets/`, and change the words, times and headlines. Total length must match the sound mix.
6. In `clip`: `npx hyperframes check --json`, then `npx hyperframes render --output ../hf.mp4 --quality high --quiet`. Six seconds took about 33 seconds.
7. Final loudness is still done our way (-14 LUFS), and the frame, black frame and sound checks still apply.

## Full-length Shorts (first done Dec 29, 2026: tornado)
- `build-tornado.py` writes the whole page from the word timings: scene cuts, headlines, captions, pills, sparks and hits. Copy it and change the cut list and the headline list. `render-clean.js` now only turns off the captions, so speed boxes, red X and REWIND stay in the footage.
- A 17 second Short takes a few minutes to render. Run it as its own background job. It stops if the shell that started it closes.
- Then export with `fin.sh`, reading the finished MP4 instead of the frames.
