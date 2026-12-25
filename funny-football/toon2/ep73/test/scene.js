async function boot(sc) { init(sc); await loadMessi(); }
const shot = (k, i) => { shoot(() => { gl.clearColor(.45, .62, .42, 1); gl.clear(gl.COLOR_BUFFER_BIT); for (let k = 0; k < 12; k++) messi(cam({ g: 1 }), k / 12, 185 + (k % 4) * 245, 520 + Math.floor(k / 4) * 560, .26); }, 0, 1, 0, {}); return cv.toDataURL('image/jpeg', .93); };
