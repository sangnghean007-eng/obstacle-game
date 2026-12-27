// Who plays, and which drawing serves which action. foot: the picture point that stands on the grass. m: metres per picture pixel.
// look: the side of the picture he faces, -1 left, 1 right (tools/check.js warns when he travels the other way).
// s: size of this drawing against the others. extra: small touches of this face only (_p pushes: [x, y, rx, ry, dx, dy]).
const CAST = {
  klose: { m: .0037, stride: 3.2,
    run: { pic: 'kl_run', look: -1, foot: [390, 955] }, windup: { pic: 'kl_wind', foot: [270, 935] }, follow: { pic: 'kl_follow', foot: [420, 945] },
    joy: { pic: 'kl_joy', look: 1, foot: [420, 985], extra: s => ({ _p: [[430, 215, 46, 34, 0, 8 * Math.abs(Math.cos(s.ph))]] }) } },
  muller: { m: .0037, phase: 1, run: { pic: 'm_sprint', look: -1, foot: [340, 940] } },
  cesar: { m: .0034,
    up: { pic: 'k_up', foot: [380, 850], shadow: 1.7 }, dive: { pic: 'k_save', foot: [600, 560], shadow: 2.2 },
    reach: { pic: 'k_vain', foot: [560, 580], shadow: 2.4, extra: s => ({ _p: [[655, 300, 60, 46, 0, 12 * eOut(s.u / .14) + 6 * Math.sin(s.t * 19)]] }) } },
  luiz: { m: .0033, phase: 2, run: { pic: 'l_run', look: -1, foot: [600, 1030], shadow: 1.2, extra: s => ({ _p: [[330, 80, 200, 110, 13 * Math.sin(s.ph - .8), 9 * Math.cos(s.ph)]] }) }, shock: { pic: 'l_horror', foot: [260, 985], shadow: 1.4 } },
  marcelo: { m: .0030, shuffle: { pic: 'marc_set', foot: [440, 925], shadow: 1.4 } },
};
