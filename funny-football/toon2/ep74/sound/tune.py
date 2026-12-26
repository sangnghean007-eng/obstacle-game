"""Ep74, his tune: python3 tune.py [out_dir] -> dieu-huyt-sao.wav (whistle, drums, brass) and noi-vong.wav (last 3 s of the film, then its first 3 s, twice)"""
import sys, json, os; from kit import *
O = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/duc-brazil-7-1/audio'; os.makedirs(O, exist_ok=True); BT = 60 / 138
W = tiles(whistle(TUNE, BT)); d = Desk(16 * BT * 2 + 8 * BT + 1.2)
d.put(W, 0, .3, 0, 'whistle_behind_the_door'); t0 = 16 * BT
for q in range(8):      # he runs on: the same whistle, dry, with a march under it
    for f, g in ((0, .16), (.667, .07), (.333, .05)): d.put(snare(), t0 + (q + f) * BT, g, .1)
    d.put(bdrum(), t0 + q * BT, .55)
d.cue.append(('drums', round(t0, 3))); d.put(whistle(A, BT), t0, .28); t1 = t0 + 8 * BT; d.cue.append(('brass_band', round(t1, 3))); d.band(t1, 16, BT, .95); d.put(horn(72, .5), t1 + 16 * BT, .2); d.put(bdrum(), t1 + 16 * BT, .5); d.put(tuba(48, .5), t1 + 16 * BT, .3)
d.save(O + '/dieu-huyt-sao.wav', -2.5); d.save(O + '/dieu-huyt-sao.mp3', -2.5); c1 = d.cue
# the join. Film times: 24.6 door shuts, 24.75 lock, silence, 25.15 G, 25.55 B ... 0.0 C
def end(d, o):
    d.boom(o + 1.6, 130, 60, .07, .7, 'door_shuts'); d.hiss(o + 1.6, .03, 200, 1500, .5)
    for h, f, g in ((1.72, 2100, .5), (1.75, 1500, .7)): d.hiss(o + h, .004, f * .7, f * 2.6, g, .2, 'lock_click' if g == .5 else None); d.boom(o + h, 300, 180, .012, .3)
    x = whistle([(79, .36), (0, .06), (83, .43)], 1., .03, .012); d.put(tiles(x[:int(.85 * S)]), o + 2.15, .24, 0, 'slow_note_1_G'); d.cue.append(('slow_note_2_B', round(o + 2.57, 3)))
def start(d, o): d.put(tiles(whistle(TUNE, BT))[:int(3.0 * S)], o, .3, 0, 'first_frame_C')
d = Desk(12)
for o in (0, 6): end(d, o); start(d, o + 3)
d.cut(6); [end(d, 6), start(d, 9)]; i = int(5.75 * S); j = int(6 * S); d.y[:, i:j] *= np.linspace(1, 0, j - i); d.save(O + '/noi-vong.wav', -5); d.save(O + '/noi-vong.mp3', -5)
json.dump({'dieu-huyt-sao.wav': {'beat': round(BT, 4), 'bpm': 138, 'cues': c1}, 'noi-vong.wav': {'note': 'film 23.0-26.0 then 0.0-3.0, played twice', 'film_times': {'door_shuts': 24.6, 'lock_click': 24.72, 'silence': [24.8, 25.15], 'slow_note_1_G': 25.15, 'slow_note_2_B': 25.57, 'first_frame_C': 0.0}}, 'opening_notes': [[round(sum(l for _, l in TUNE[:i]) * BT, 3), round(TUNE[i][1] * BT, 3)] for i in range(len(TUNE)) if TUNE[i][0] and sum(l for _, l in TUNE[:i]) * BT < 3]}, open(O + '/dieu-huyt-sao.json', 'w'), indent=1)
