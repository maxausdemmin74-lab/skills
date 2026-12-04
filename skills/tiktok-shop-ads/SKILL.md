---
name: tiktok-shop-ads
description: Workflow for producing German TikTok-Shop affiliate ad videos (animated comedy sketches with AI voices). Use whenever the user sends product screenshots and asks for a video, a sketch, a hook or a bio for a TikTok Shop product.
---

# TikTok-Shop-Werbevideos – fester Ablauf

**Neue Sitzung: zuerst `HANDOFF.md` lesen (Stand, Stimmen, Regeln, offene Projekte, Toolkit).**

Antworte auf Deutsch und sprich den Nutzer mit „Chef“ an.

## 1. Immer zuerst das Skript – NICHTS generieren oder rendern vorher

Bevor ElevenLabs-Credits verbraucht oder ein Video gerendert wird, schickst du **zuerst nur das Skript** zur Freigabe:

- Konzept/Idee in 1–2 Sätzen
- Hook (max. 3 Sekunden bis zum ersten Knall/Gag)
- Szene für Szene: wer sagt was (exakter Wortlaut), was passiert im Bild, welche Einblendungen/Sounds
- geschätzte Länge (Ziel: ca. 30 s)
- ggf. 1–2 alternative Hooks zur Auswahl

Erst nach dem Okay des Nutzers: Stimmen generieren, Bilder schneiden, rendern.
Bei späteren Änderungen am Text gilt dasselbe: erst den neuen Wortlaut zeigen, dann generieren.

## 2. Credits sparen

- Pro Satz nur **eine** Aufnahme generieren; nur bei schlechter Qualität nachgenerieren.
- Bereits vorhandene Aufnahmen wiederverwenden, nur geänderte Zeilen neu erzeugen.
- Soundeffekte möglichst selbst synthetisieren.
- Auf Nachfrage den Verbrauch über `/v1/user/subscription` nennen.

## 3. Stil

- Starke Hook in den ersten 3 Sekunden, Produkt + Kaufgrund früh zeigen.
- Knackig, ca. 30 Sekunden.
- Humor/Beleidigungen sind erwünscht, wenn der Nutzer sie verlangt.
- Klang „A“: trocken, kein Hall; Musik nur ganz leise im Hintergrund.
- Keine Gesundheits-/Wirkversprechen, keine gefälschten Vorher/Nachher, keine erfundenen Preise – Preise nur aus den Screenshots.

## Preisangaben (Regel vom Chef)
- Standard: **nicht den genauen Preis nennen**, sondern „**unter X €**“ (nächste runde Zahl darüber, z. B. 22,79 € → „unter 25 €“, 39,96 € → „unter 40 €“). So klicken mehr Leute aufs Produkt.
- Den **genauen Preis nur**, wenn er besonders attraktiv ist (z. B. großer Rabatt, Coupon-Knaller).
- Muss immer **wahr** sein: „unter X“ nur, wenn der echte Preis darunter liegt. Gilt der Preis nur mit Coupon, dann „**mit Coupon unter X €**“.

## 4. Vor dem Abschicken prüfen

- Fertigen Ton per Spracherkennung prüfen, Lautstärke ca. −14 LUFS.
- Vorschau-Frames ansehen (Überlappungen, abgeschnittene Texte).
- Danach Video + Bio (Kopierfeld mit Hashtags) liefern.

## Laufende Projekte
Gespeicherte Projekte liegen in `projects/`. Wenn der Chef z. B. „Mach weiter mit Rasiervideo Gillette“ sagt, zuerst `projects/rasiervideo-gillette.md` lesen und dort weitermachen.
