"""times.json for the drawing code from the sound thread's file: python3 times.py <nhap-nhip-N.json>.
The sound file lists when things are heard; the bench code (bench.js, bench2.js) wants its own cue names, given here as seconds from the start of each shot."""
import json, sys
d = json.load(open(sys.argv[1])); S = d['shots']
CUE = dict(bench=dict(picture_lands=.55, gulp_1=1.0, gulp_2=1.3, gulp_3=1.6, gulp_4=1.9, gulp_5=2.2, bottle_empty=2.62, knees_press=2.92, knees_press_again=3.18), g1=dict(he_gets_up=0, whistle=.12, corner=.87, cut_bench_he_jumps=3.65, he_freezes=4.45, sits=4.95),
    g2=dict(he_gets_up=0, whistle=.55, cut_bench_he_sits_AFTER_THIS_ONE=3.95), g3=dict(he_gets_up=0, whistle=.12, cut_bench_sits=2.65), g4=dict(he_gets_up=0, whistle=.12), g5=dict(he_gets_up=.45, whistle=.50), quiet=dict(cut_his_knees_knock=2.05, knees_go_on=3.09), sprint=dict(referee=.12, referee_goes_on=.56, he_runs_with_whole_tune=1.0, toilet_door_slams=2.84))
for k, c in CUE.items(): S[k]['points'].update({n: round(S[k]['from'] + v, 3) for n, v in c.items()})
json.dump(d, open(__file__.replace('times.py', 'times.json'), 'w'), indent=1)
