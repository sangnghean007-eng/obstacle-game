// v4 timeline: [shot, seconds]. audio5.py reads this same file, so picture and sound can never drift apart.
// The spine is one frozen frame: Kolo Muani one on one at 120+3'. Hook: the frame. Middle: how they got there. Twist: the goal France dream about. Truth: the leg.
const TL = [["THUMB",0.1],["FACE",1.35],["RUNH",1.95],["OVER",2.45],["HANG",2.35],["REW",0.55],
["G23",0.95],["G36",0.95],["DONE",2.7],["PEN",1.35],["NET80",1.1],["CLOCK",2.65],
["NOD",1.8],["WIND",1.2],["FLY",0.75],["GLOVE",1.1],["NET81",1.05],["ROAR",1.0],["CROWD",0.8],["RUB",1.1],
["EXT",1.4],["AGAIN",1.75],["G118",0.9],["NET118",0.75],["CELE",1.3],["WEEP",2.1],
["RUN",1.2],["PHOTO",1.9],["KFACE",2.5],["REACH",2.2],["BOOT",1.25],
["DNET",1.05],["DCROWD",1.0],["DENG",1.75],["GLITCH",3.05],
["BREATH",0.7],["BALL",1.1],["SMASH",0.5],["SAVE",0.65],["KEEP",1.35],["LEG",2.1],["HEADS",2.4],
["PENS",1.8],["COS",1.0],["THROW",1.5],["MONT",2.0],["NETM",1.2],["SHIRT",1.05],["LIFT",1.5],["KISS",2.2],["CUT",1.35],
["LAST",4.1],["Q",4.7],["END",0]];
const T = {}; TL.reduce((a, [k, d]) => (T[k] = +a.toFixed(3), a + d), 0);
// narrator: [line, shot, seconds after the cut]; lengths and words come from nar.js
const NAR = [["n1","THUMB",0.12],["n2","OVER",0.0],["n3","HANG",0.55],["n4","G23",0.02],["n5","CLOCK",0.27],["n6","EXT",0.05],["n7","RUN",0.05],["n8","KFACE",0.05],["n9","REACH",0.08],["n10","BOOT",0.02],["n15","DCROWD",0.25],["n16","GLITCH",0.12],["n11","LEG",0.12],["n12","PENS",0.02],["n13","LAST",0.2],["n14","Q",0.1]];
