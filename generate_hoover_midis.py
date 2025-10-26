import mido, random, os, zipfile
from mido import Message, MidiFile, MidiTrack, bpm2tempo

num_files = 100
bpm = 190
ticks_per_beat = 480
tempo = bpm2tempo(bpm)
out_dir = "hoover_midis"
os.makedirs(out_dir, exist_ok=True)

# G-Moll-Skala
g_minor = [55, 57, 58, 60, 62, 63, 65]

def make_hoover_midi(path, complex_pattern=False):
    mid = MidiFile(ticks_per_beat=ticks_per_beat)
    tr = MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=tempo))
    step = int(ticks_per_beat / 4)

    if not complex_pattern:
        for _ in range(4):
           n = random.choice(g_minor)
            tr.append(Message('note_on', note=n, velocity=100, time=0))
            tr.append(Message('note_off', note=n, velocity=64, time=step))
    else:
        for _ in range(4):
            base = random.choice(g_minor)
            chord = [base, base+7, base+12]
            for n = random.choice(g_minor)
                tr.append(Message('note_on', note=n, velocity=100, time=0))
            for n in chord:
                tr.append(Message('note_off', note=n, velocity=64, time=step//2))
            stab = random.choice(g_minor)
            tr.append(Message('note_on', note=stab, velocity=110, time=0))
            tr.append(Message('note_off', note=stab, velocity=64, time=step//2))
    mid.save(path)

for i in range(1, num_files+1):
    make_hoover_midi(os.path.join(out_dir, f"Hoover_{i:03}.mid"), i > 50)

with zipfile.ZipFile("HooverMIDIs.zip", "w") as z:
    for f in os.listdir(out_dir):
        z.write(os.path.join(out_dir, f), f)
