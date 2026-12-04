# Übergabe – Stand 04.12.2026

Neue Sitzung? Zuerst `SKILL.md` lesen, dann diese Datei. Antworten immer auf Deutsch, den Nutzer „Chef“ nennen, kurz halten.

## Werkzeuge (toolkit/)
- `lib/figs.py`: Comic-Figuren.
  - `kevin(W,mood,talk,blink,t,hold,hx,hy,tilt,gesture,cap,beard,hoodie,capc,skin,tag,hairstyle,stubble,specs,beardc,sk,earring,hairc,buff)`
  - `sarah(W,mood,talk,blink,t,hold,hx,hy,tilt,gesture,hair,pulli,glasses,oma,face,neck,curls)`
  - Moods: happy, smug, shock, sad, annoyed, flirty.
- `lib/music4.py`: Hintergrundbeat + SFX.
  - Aufruf: `python music4.py DAUER out.wav '{"rimshot":[t],...}'`
  - SFX: pop, whoosh, ding, wahwah, rimshot, crash, boing, snort, pigfx(pig.wav), laugh/laughs(laugh.wav), scratch, buzz, boom, duun.
  - Die WAV-Dateien aus `sfx/` müssen im Arbeitsordner liegen.
- `lib/el.py`: `tts(voice_id, text, out, model="eleven_v3", stab=0.5)`. Mit v3 gehen Tags wie [shouting], [laughs].
- `lib/nat.py`: `tts(vid, text, out, model, stab, style)`, z. B. mit eleven_multilingual_v2.
- Der ElevenLabs-Key wird über den Proxy eingesetzt: Header `xi-api-key: proxy-injected`.
- `fonts/`: Oswald-Schrift (tgz). Weitere Schriften: Inter liegt unter /usr/share/fonts/opentype/inter, Emoji unter NotoColorEmoji.
- **Einrichtung:** venv mit transformers, torch, soundfile, numpy, scipy, pillow. Dazu ffmpeg mit rubberband. Spracherkennung zum Prüfen: openai/whisper-small.

## Pipeline
1. `gen_*.py`: Stimmen erzeugen (1 Aufnahme pro Satz) → `*_res.json`
2. `assemble_*.py`: Stille schneiden, Tempo per rubberband, Wort-Zeitpunkte per Whisper → `voice.wav`, `timing.json`. Danach die Klangkette „A“ (trocken).
3. `make_*.py preview out.png t1,t2` → Vorschau-Bilder. `make_*.py full ../X.mp4` → fertiges Video. Mix: Musik 0.05 mit Sidechain, SFX 0.3, loudnorm −14.
4. Ton per Whisper prüfen, Vorschau ansehen, Video + Bio schicken.

## Stimmen
- Max = JUAN `lx8LAX2EUAKftVz0Dk5z`
- Tom = **Dylan `5Axpbpycg8qWQ7LexavI`** (eleven_v3, stab 0.0, lebendig). Früher war Tom BEN `aTTiK3YzK3dXETpuDE2h`.
- Mila = LUCY `KXxZd16DiBqt82nbarJx`
- Oma = Oma Elisabeth `nztoarMvjgs3c0c5DINJ`
- Englisch: Liam `TX3LPaxmHKxFdv7VOQHJ`, Will `bIHbv24MWmeRgasZH58o`, Jessica `cgSgspJ2msm6clMCkdW9`, Grandma Oxley `vFLqXa8bgbofGarf6fZh`
- ElevenLabs-Verbrauch zuletzt: ca. 21k von 131k (Reset am 29.12.).

## Figuren
- Max: Bodybuilder (buff), Tolle, Ohrring, schwarzes Tanktop
- Tom: roter Bart, Cap
- Mila: blond
- Oma: graue Haare, Brille, Perlenkette
- Jana: brauner Dutt, türkis

## Regeln (wichtig wegen TikTok-Verstößen)
- Erst das Skript zeigen, generieren erst nach dem OK. Sparsam mit Credits.
- **Keine fremden Videoaufnahmen.** Es gab schon −24 Punkte wegen unoriginaler Inhalte. Herstellerbilder nur kurz und in Bewegung zeigen.
- **Keine Beleidigungen oder Schockwörter** wie „Bastard“, „Hurensohn“, Sex-Begriffe oder den 💀-Schock-Effekt. Es gab schon −4 Punkte wegen „schockierender Inhalte“.
- Keine Wirk- oder Gesundheitsversprechen, keine erfundenen Zahlen.
- Preis immer als „mit Coupon unter X €“ angeben.
- Echte Produkt-Action kommt über **Higgsfield-Clips im Handy** (UGC-Look, ohne Gesicht, ca. 20 % des Videos). Beim Posten „KI-generierte Inhalte“ aktivieren.

## Offene Projekte
1. **GilletteLabs Body (i5 Trimmer + Rasierer)**: `toolkit/projects/gillettelabs_body/`
   - Sketch „Haar-Pulli“: Mila: „Tom, zieh doch mal den Pulli aus…“ → Tom: „Hä?! Ich hab doch gar keinen PULLI an!“ → Max wirft den Trimmer („Hier, FANG!“), Tom springt hoch und fängt ihn → Vorteile + Handy-Clip → Tom rasiert sich, das Tattoo „MILA ❤“ kommt zum Vorschein → Preis „mit Coupon unter 55 €“.
   - **Offen:**
     - **X1 ist entschieden:** `voices/X1_final_HierFang.mp3` („Hier, fang!“, kleingeschrieben mit eleven_multilingual_v2. Großgeschriebenes „FANG“ wird englisch „Fäng“ ausgesprochen.)
     - Wir warten auf den Higgsfield-Clip, erst dann assemble und rendern.
     - Den Higgsfield-Clip in das Handy einbauen (`phone_ph` → `CLIPF`, wie bei kuss_v/mer2_v).
   - Hinweis: Die Pfade in den Skripten zeigen auf den alten Scratchpad-Ordner. Vor dem Rendern anpassen bzw. die Dateien in einen Arbeitsordner kopieren.
2. **Rocka Protein (Choco Lovers Bundle)**: Skript „Kreide vs. Milchshake“ wurde vorgeschlagen. Noch keine Freigabe, noch keine Stimmen.
3. **Halara Stoffhose / KI-Creatorin „Lea“**: Higgsfield-Prompt für die Creatorin wurde gegeben (kurvige, sportliche Figur, neutrales Outfit). Es wird später eine andere Hose genommen.
4. **Rasiervideo Gillette Fusion One (Kuss-Test)**: fertig. Plan in `projects/rasiervideo-gillette.md`.

## Fertige Videos (nur in der alten Sitzung, nicht im Repo)
Gillette_Kusstest, Meroda_v2, TooFaced_Bronzer_v2, Wavytalk_Blowout_v4, Unverschaemt_v5, SnortFunny_Oma_v2, ProFuel_Creatin_v3, Mirage_SandalMusk_v3 und weitere. Wenn sie gebraucht werden, schickt der Chef sie erneut.
