// v3 timeline: [shot, seconds]. audio5.py reads this same file, so picture and sound can never drift apart.
const TL = [["FACE",1.3],["OVER",1.15],["HANG",1.25],["REW",0.8],
["G23",1.2],["G36",1.0],["DONE",1.95],["STARE",1.0],["PEN",1.35],["NET80",1.15],["CLOCK",1.9],
["DUEL",1.65],["RAB",0.95],["NOD",1.8],["WIND",1.25],["FLY",0.75],["GLOVE",1.15],["NET81",1.05],["DOWN",0.95],["ROAR",1.75],["CROWD",1.25],["BROKE",1.2],["RUB",1.15],
["EXT",1.45],["AGAIN",1.65],["G118",0.9],["NET118",0.75],["CELE",1.25],["WEEP",2.3],
["RUN",1.1],["REACH",1.3],["BREATH",0.8],["BALL",1.25],["SMASH",0.5],["SAVE",0.85],["KEEP",1.4],
["PENS",0.8],["COS",1.05],["THROW",1.6],["TCH",0.42],["WIDE",0.6],
["MONT",2.5],["NETM",1.25],["SHIRT",1.2],["LIFT",2.0],["KISS",2.35],["SIT",2.0],["CUT",1.75],["Q",4.0],["END",0]];
const T = {}; TL.reduce((a, [k, d]) => (T[k] = +a.toFixed(3), a + d), 0);
