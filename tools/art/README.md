# Art of the welcome page, the advice card and the constitution card (D-UI4)

The three pictures in `app/src/main/res/drawable-nodpi/` are drawn by the scripts in this folder. They are original
work: nothing is copied from a stock image, a font or a clip art collection, so no third party licence applies.

| Picture | Script | Size | Used by |
|---|---|---|---|
| `art_welcome.webp` | `hero.py` | 1170 by 1500 | `DawnWindow` in `OnboardingScreen.kt` |
| `art_frieze.webp` | `frieze.py` | 1800 by 300 | `AdviceCard` in `TodayParts.kt` |
| `art_emblem.webp` | `emblem.py` | 1024 by 1024 | `ConstitutionCard` in `MoreScreen.kt` |

Regenerate one (Python 3 with `playwright` and its Chromium, `Pillow`, and optionally `numpy` for the dithering):

```
cd tools/art
python3 hero.py   && python3 render.py hero   1170 1500   # writes hero.svg, hero.png, hero.webp
python3 frieze.py && python3 render.py frieze 1800 300
python3 emblem.py && python3 render.py emblem 1024 1024
cp hero.webp ../../app/src/main/res/drawable-nodpi/art_welcome.webp
```

The scripts use fixed random seeds, so the same input gives the same file.

`hero.py` fixes where the winged sun sits (`OX`, `OY`, `R`). `OnboardingScreen.kt` carries the same numbers
(`ART_WIDTH`, `ART_HEIGHT`, `ART_DISK_Y`, `ART_MARK_HEIGHT`) and lays the alef mark on the sun from the scale of the
crop. If the sun moves in the picture, change both. `python3 preview.py hero.webp preview.png` shows the picture
cropped to windows of several heights with the mark on it, using the same arithmetic as the app.

Keep the top of the welcome picture calm (stars and rays only): a short window crops the picture from the top.
Keep any new ornament free of hexagons and eight-pointed stars; the owner asked for them to go (D-UI4).
