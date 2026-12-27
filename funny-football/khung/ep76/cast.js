// Who plays, and which drawing serves which action. Italy's goal is on the right of the screen: Zidane jogs left, strikes to the right.
const CAST = {
  zidane: { m: .0028, stride: 3.0,
    run: { pic: 'z_jog', look: -1, foot: [170, 1225] }, stare: { pic: 'z_stand', foot: [185, 1255], shadow: .9 },
    charge: { pic: 'z_butt', look: 1, foot: [420, 1090], shadow: 1.3 }, butt: { pic: 'z_butt', look: 1, foot: [420, 1090], shadow: 1.4 }, walk: { pic: 'z_back', foot: [225, 1165], act: 'walkoff' } },
  materazzi: { m: .0029, stride: 3.0, phase: 1.5,
    run: { pic: 'm_walk', look: -1, foot: [330, 1230], extra: s => ({ armA: 10 * Math.sin(s.t * 9), _p: [[265, 285, 40, 22, 0, 9 * Math.abs(Math.sin(s.t * 11))]] }) },
    fly: { pic: 'm_hit', foot: [430, 1000], shadow: 1.3 }, writhe: { pic: 'm_lie', foot: [430, 480], shadow: 1.7 }, peek: { pic: 'm_peek', foot: [430, 530], shadow: 1.7 } },
  buffon: { m: .0029, stride: 4.4,
    jolt: { pic: 'b_shock', foot: [360, 1140], shadow: 1.2 }, run: { pic: 'b_run', look: -1, foot: [330, 1125], shadow: 1.3, extra: s => ({ _p: [[215, 300, 60, 40, 0, 12 * Math.abs(Math.sin(s.t * 10))], [400, 130, 90, 80, 10 * Math.sin(s.ph - .6), 8 * Math.cos(s.ph)]] }) } },
  elizondo: { m: .0029, stride: 3.6,
    run: { pic: 'e_run', look: -1, foot: [280, 1140], shadow: 1.2, extra: s => ({ armB: 13 * Math.sin(s.ph), _p: [[215, 270, 60, 45, -7 * Math.abs(Math.sin(s.t * 14)), 0]] }) } },
};
