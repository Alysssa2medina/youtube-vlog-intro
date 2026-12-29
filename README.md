# youtube-vlog-intro

Editing scripts for the Life with us Four YouTube channel. They cut a vlog together from phone clips, add subtitles, section titles and bleeps, put the channel intro after the opening teaser, and make a vertical short from the same clips.

First used for the [Bruno Mars vlog](https://www.youtube.com/watch?v=udwks29E0Gs) and [its short](https://www.youtube.com/shorts/4cqdEiWWba0).

No videos are stored here. The scripts read them from a `work` folder that Git ignores.

## What each script does

| Script | What it does |
| --- | --- |
| `scripts/edl.py` | The cut list for the vlog: which clip, start and end, subtitles, bleeps, titles. **Edit this for a new vlog.** |
| `scripts/render.py 0 1 2` | Renders those pieces of the cut list. Pieces that haven't changed are skipped. |
| `scripts/join.py` | Joins all the pieces into `work/bm/vlog.mp4`. |
| `scripts/intro.py` | Joins the pieces again with the channel intro added, as `work/bm/vlog_i.mp4`. `AT` is the piece the intro goes before. |
| `scripts/short.py 0 1 2`, then `scripts/short.py join` | Makes the vertical short, `work/bm/short.mp4`. Its cut list is at the top of the file. |
| `scripts/dl.sh`, `scripts/prep.sh` | Download a clip, then pull out its sound and a strip of pictures. |
| `scripts/asr.py`, `scripts/words.py` | Turn speech into text with the time of each word. |
| `scripts/strips.py`, `scripts/check_sheet.py`, `scripts/short_sheet.py` | Make picture sheets for checking clips and finished pieces. |
| `scripts/face.py`, `scripts/paths.py` | Shared helpers: finding faces, and where the files live. |

## The Night Shift vlog

`scripts/nightshift/` makes a widescreen vlog from upright phone clips, plus a promo reel. Set `NS_WORK` to a work folder holding `n/` (clips converted to upright 30 fps, named by number, such as `n/9872.mp4`) and `photo.jpg` (the closing picture).

| Script | What it does |
| --- | --- |
| `edl.py` | The cut list. Layouts: one square clip on a soft background, zoomed to fill, or three clips side by side. |
| `music.py $NS_WORK/mus` | Plays public-domain carols with a free sound font. Needs `fluidsynth` and `fluid-soundfont-gm`. |
| `render.py 0 1 2` | Renders those pieces. |
| `join.py intro.mov` | Joins everything, adds the music and channel intro, and writes `vlog.mp4`. |
| `reel.py 0 1 2`, then `reel.py join` | Makes the upright promo reel, `reel.mp4`. |

The lettering uses the same four fonts as the short reels (folder `$NS_WORK/inst`, or set `FONTS`). `NATURAL=1` in front of a join leaves out the carols and keeps only the real sound.

## Setup

Needs Python 3, ffmpeg and the Inter font.

```
pip install -r requirements.txt
```

Put the files here, or set `VLOG_WORK` to a different folder:

```
work/
  bm/raw/          phone clips (IMG_1234.MOV)
  intro/intro.mov  the channel intro
  m/               models: fl.task (MediaPipe face landmarker) and
                   sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/ (speech to text)
```

`render.py` and `short.py` can run from anywhere. Run `prep.sh` with a clip's file name. Run `asr.py`, `words.py`, `strips.py` and `check_sheet.py` from inside `work/bm`.

## Making a vlog

1. Put the clips in `work/bm/raw`.
2. Write the cut list in `scripts/edl.py`. Run `python3 scripts/edl.py` to see the timing.
3. Render every piece: `python3 scripts/render.py $(seq 0 98)`, using your own last number.
4. Run `python3 scripts/join.py`, then `python3 scripts/intro.py`.
5. Watch the whole thing before posting.

## Short reels with words on screen

`scripts/reels/reels.py` holds the shot lists for the 2026 recap and the 3:29 AM reel. Set `REEL_WORK` to a folder with the clips in `n/`. Every clip keeps its own real sound; `mu` and `fx` in a shot list add music or sound effects only when wanted. Then run `python3 scripts/reels/reels.py recap`, and `python3 scripts/reels/reels.py recap join`. `scripts/reels/pop.py` makes the recap music and `scripts/reels/sfx.py` makes the sound effects (put them in `sfx/`). The fonts are Inter Tight, Jost and Playfair Display, saved in `inst/` as RBold, RThin, RSerif and RSerifIt.
