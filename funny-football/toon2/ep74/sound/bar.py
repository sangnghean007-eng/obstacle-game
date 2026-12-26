"""Ep74, the crossbar (film 15.5-21.0 s), 5.5 s: python3 bar.py [out_dir]
The band is one note from the end of its phrase when he shoots. It stops dead. The bar itself rings that missing note (C)."""
import sys, json, os; from kit import *
O = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/duc-brazil-7-1/audio'; F0 = 15.5
WAVE, HIDE, SQUIRT, TOUCH, SHOT, DING, NET, KNEES, GRIN = .15, .75, 1.55, 2.3, 2.75, 3.1, 4.0, 4.4, 4.95
def build(chirp):
    d = Desk(5.5); beat = (SHOT) / 7        # 7 beats of the last 8: bar 3-4 of the tune, the 8th beat never comes
    c = rd('ep70/crowd_tense.mp3'); d.put(nrm(c, .05)[:int(3 * S)], 0, .9); d.band(0, 7, beat, .8, start=8)
    t = tt(.16); d.put(filt(R.normal(size=len(t)), 500, 3500) * np.sin(np.pi * t / .16), WAVE, .12, 0, 'he_waves'); d.put(filt(R.normal(size=len(t)), 500, 3500) * np.sin(np.pi * t / .16), WAVE + .3, .12)
    for i in range(3): t = tt(.09); d.put(np.sin(2 * np.pi * np.cumsum(620 + 90 * i + 900 * t / .09 * (1 if i % 2 else -.4)) / S) * np.sin(np.pi * t / .09), HIDE + .2 * i, .10, .3, 'ball_squeaks_in_mullers_arms' if i == 0 else None)
    t = tt(.13); d.put(np.sin(2 * np.pi * np.cumsum(420 + 2100 * (t / .13) ** 2) / S) * np.minimum(1, t / .01) * np.exp(-t / .09), SQUIRT, .3, .2, 'ball_squirts_out'); d.boom(SQUIRT, 220, 90, .03, .4)
    d.put(nrm(rd('ep73/ball_touch.wav'), .20), TOUCH, 1, 0, 'first_touch'); d.hiss(TOUCH, .01, 700, 4500, .35)
    d.cut(SHOT)                                                                                            # everything, at once
    k = rd('penalty_kick_net.mp3'); k = k[np.argmax(np.abs(k) > .12 * np.abs(k).max()):][:int(.09 * S)]; d.put(k / np.abs(k).max() * .75, SHOT, 1, 0, 'left_foot_shot_and_total_stop'); d.hiss(SHOT, .014, 700, 6000, .95); d.boom(SHOT, 150, 48, .07, .9)
    t = tt(.24); d.put(filt(R.normal(size=len(t)), 900, 4200) * np.sin(np.pi * (t / .24) ** 1.5), DING - .26, .03, 0, 'everyone_breathes_in')
    d.cut(DING, 6); t = tt(1.0); f = hz(84); y = 0
    for m, a, q in ((1, .8, .16), (1.007, .5, .16), (2.756, .6, .13), (2.77, .35, .13), (5.40, .35, .05), (8.93, .2, .02)): y = y + a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / q)
    d.put(y * np.interp(t, [0, .001, .75, .9, 1], [0, 1, 1, 0, 0]), DING, .40, 0, 'DING'); d.boom(DING, 260, 120, .03, .7); d.hiss(DING, .004, 2500, 11000, .5)
    t = tt(.34); n = filt(R.normal(size=len(t)), 1300, 6500) * (np.exp(-((t - .03) / .025) ** 2) + .55 * np.exp(-((t - .12) / .05) ** 2) + .2 * np.exp(-((t - .24) / .05) ** 2)); d.put(n, NET - .01, .075, 0, 'ball_drops_in_tiny_net'); d.boom(NET + .13, 90, 55, .03, .16, 'ball_on_grass')
    for i, h in enumerate((KNEES, KNEES + .09)): d.boom(h, 105, 52, .05, .28 - .08 * i, 'mullers_knees' if i == 0 else None, .3); d.hiss(h, .02, 250, 1600, .22, .3)
    if chirp: d.put(tiles(whistle([(91, .5), (96, 1.1)], .2), .2), GRIN, .11, 0, 'his_grin_rises_two_note_whistle')
    for i, h in enumerate((4.65, 4.80, 4.94)): d.boom(h, 95, 58, .035, .13 - .02 * i, 'julio_cesar_beats_the_grass' if i == 0 else None, -.4); d.hiss(h, .012, 300, 1500, .07, -.4)      # small, and far off
    return d
if __name__ == '__main__':
    d = build(True); d.save(O + '/xa-ngang.wav', 1.5); d.save(O + '/xa-ngang.mp3', 1.5); build(False).save(O + '/xa-ngang-khong-huyt-cuoi.wav', 1.5)
    json.dump({'file': 'xa-ngang.wav', 'dur': 5.5, 'film_start': F0, 'cues': [{'t': t, 'film': round(F0 + t, 3), 'sound': n} for n, t in sorted(d.cue, key=lambda a: a[1])], 'silence': [round(DING + .5, 2), NET], 'music_beats': [round(i * SHOT / 7, 3) for i in range(7)]}, open(O + '/xa-ngang.json', 'w'), indent=1)
