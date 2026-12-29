// Everybody is a puppet (core/puppet.js); sizes of the sheets are matched here. BUST: half-length drawing with one neck joint [w, h, neck x, neck y].
window.PSCALE = { RS: 1.2, TI: 1.2, FE: 1.16, RC: 1.12, TI_4: 1.12, DI: 1.2, DF: 1.2, MU: 1.18, SE: 1.35, SF: 1.35, SG: .74, SI: .74, SD: .82 };
const CAST = {}, RIG = {}, BUST = { RB_1: [520, 848, 300, 330] };
// Ep80: size on the screen of every new drawing (screen pixels per pixel of the drawing); filled in after cutting
const S80 = new Proxy({}, { get: () => .90 });
