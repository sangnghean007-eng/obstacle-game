for (const k in SH) if (A81[k] !== undefined) { const f = SH[k][2]; SH[k][2] = t => { const day = k === 'o2'; DT = day ? DTS.day : DTS.n; window.NIGHT = day ? 0 : 1; f(t); window.NIGHT = 1; }; }
