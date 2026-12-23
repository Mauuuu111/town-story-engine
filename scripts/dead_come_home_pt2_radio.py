"""Radio voice: the hospital's two lines go through a narrow, slightly crushed band with a little real static under them."""
import os, shutil, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
A = 'bounce/clips/dead_home_pt2/audio/'
if not os.path.exists(A + 'vo_clean.wav'): shutil.copy(A + 'vo.wav', A + 'vo_clean.wav')
x, sr = sf.read(A + 'vo_clean.wav', always_2d=True); y = x.copy()
st, s2 = sf.read('assets/sfx/radio_crackle.wav'); assert s2 == sr, (s2, sr)
bed = st[int(.15 * sr):int(1.25 * sr)]; bed = np.concatenate([bed, bed[::-1]]); bed = bed / np.sqrt((bed ** 2).mean())
bp = butter(4, [350, 3200], 'bandpass', fs=sr, output='sos')
for a, b in ((37.10, 43.32), (50.34, 52.57)):
    i, j = int(a * sr), int(b * sr); seg = x[i:j]
    r0 = np.sqrt((seg ** 2).mean()); z = sosfiltfilt(bp, seg, axis=0); z = np.tanh(z / np.abs(z).max() * 2.6)
    z = sosfiltfilt(bp, z, axis=0); z *= r0 / np.sqrt((z ** 2).mean()) * 0.95
    n = np.resize(bed, len(z))[:, None] * r0 * 0.055
    f = int(.03 * sr); w = np.ones(len(z)); w[:f] = np.linspace(0, 1, f); w[-f:] = np.linspace(1, 0, f); w = w[:, None]
    y[i:j] = seg * (1 - w) + (z + n) * w
sf.write(A + 'vo.wav', np.clip(y, -.98, .98), sr, subtype=sf.info(A + 'vo_clean.wav').subtype); print('radio ok', len(y) / sr)
