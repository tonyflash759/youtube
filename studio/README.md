# Nothing But Cars studio

How Claude makes one Short. Read `scripts/STYLE-GUIDE.md` first: it holds the playbook, results log and used topics.

## Rules
- Nothing goes on YouTube without the owner's yes to that exact video. No paid tools except Blake's voice (about 4 cents a Short, existing Speko credit).
- Every fact checked against an official source. No repeated topics. No reused looks.
- Hook of 10 words or fewer. Voice line ends "Subscribe for a new car secret daily!"
- Finish one Short completely before starting the next. At most 2 rounds of visual fixes, then stop and report.

## Setup on a fresh machine
1. Make a work folder with `web/` holding `car.glb`, `package.json`, `package-lock.json`. Run `npm ci` in `web/`.
2. `pip install numpy scipy soundfile pocketsphinx`
3. Copy `engine/` to `work/v9` and link it: `ln -s ../v9/web web/v9`. Playwright and Chromium come with the cloud machine.
4. From `web/`: `python3 -m http.server 8123 --bind 127.0.0.1`
5. Change `/v8/` to the new folder name in `web/short.html` and `web/render.js`.

## Make one
1. Script, then one Speko `audio_synthesize` call: voice `a167e0f3-df7e-4d52-a9c3-f949145efdab` (Blake), model `sonic-3`, provider cartesia. Save as `tts/blake_raw.wav`.
2. Write the words into `web/timing.json`, then `python3 tts/align.py`. Unknown words need sounds added in that file.
3. Edit scenes in `web/short.html`. Cuts are word numbers in `C`. Set `length:` in `web/render.js` to the number in `n.txt`.
4. `bash sheet2.sh` in `web/` for a contact sheet. Fix, then render with 4 workers (`node render.js f 0 4` to `3 4`), about 6 minutes for 31 s.
5. `python3 tts/mix.py`, then `bash fin.sh` (edit the names inside). Check frame count, sound level near -14 LUFS, and tiles.
6. Save page: copy `page/index.html`, swap title, description and filename. Publish privately with the downloads capability.
7. Save the script, video and thumbnail here, and add the topic to the used list.

3D car: "Car Concept" by Eric Chadwick / Darmstadt Graphics Group (Khronos glTF Sample Assets), CC BY 4.0 (modified). Keep this credit in every description.
