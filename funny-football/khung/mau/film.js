// Sample scene: Klose's 23rd-minute goal (Brazil 1-7 Germany, 2014): Müller sets him up, César saves, Klose scores the rebound with his right foot.
// Metres: goal line z = 0, middle of the goal x = 0, the pitch goes to z = 105. Time in seconds from the start of the scene.
const S1 = 1.25, SV = 1.43, S2 = 2.0, IN = 2.32;                          // first shot, save, second shot, ball in the net
SCENE('g1', { dur: 4.2, net: IN,
  cam: { follow: 'klose', off: [-9.4, 1.8, -1.0], look: [0, 2.35, -1.5], f: 1230, sy: 190, soft: 1.0 },   // rides along the touchline side of Klose, goal on the left
  men: {
    klose: { path: [[0, -1.0, 14.6], [1.05, -2.7, 7.4], [S1, -2.8, 6.3], [S2 - .2, -2.95, 5.3], [S2, -3.0, 4.75], [2.45, -3.4, 4.0], [3.0, -4.3, 5.2], [4.2, -5.2, 10.6]], acts: [[0, 'run'], [S1, 'kick'], [S1 + .32, 'run'], [S2, 'kick'], [S2 + .48, 'joy']] },
    muller: { path: [[0, 4.2, 15.5], [1.2, 3.2, 8.6], [2.4, 1.6, 5.2], [4.2, .4, 1.6]], acts: [[0, 'run']] },
    cesar: { path: [[0, -1.0, .8], [1.0, -2.3, 1.3], [SV, -2.2, 2.0], [1.9, -2.0, 2.2], [2.5, -2.7, 1.4], [4.2, -3.3, 1.0]], acts: [[0, 'up'], [SV - .12, 'dive', { high: .4 }], [S2 + .1, 'reach']] },
    luiz: { path: [[0, 1.6, 10.6], [1.2, 1.2, 4.8], [2.3, .2, 2.2], [3.0, .5, 1.8], [4.2, 2.6, 2.6]], acts: [[0, 'run'], [IN + .15, 'shock']] },
    marcelo: { path: [[0, 5.0, 12.4], [1.3, 4.0, 6.2], [2.4, 2.8, 4.0], [4.2, 4.8, 3.4]], acts: [[0, 'shuffle']] },
  },
  ball: [[0, 3.4, .36, 14.2], [S1, -2.85, .42, 5.35, .1], [SV, -1.25, .85, 3.0, .1], [S2, -3.15, .40, 3.8, .7], [IN, -3.7, .9, -1.6, .25], [IN + .4, -3.6, .36, -1.2], [4.2, -3.4, .36, -.8]],
  words: [[SV, S2 - .05, 'SAVED!', 540, 520, 150, WH], [IN, 4.2, 'GOAL!', 540, 520, 220, YE]],
});
