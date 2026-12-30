"""Model temporal Bab 3. State memakai nama simbolik; kode biner RTL hanya muncul saat ekspor vektor."""
import random, sys
from enum import Enum, auto


class State(Enum):
    IDLE = auto()
    LOAD = auto()
    EXECUTE = auto()
    DONE = auto()


# (state, nama masukan yang ditunggu, state tujuan); None = selalu pindah
ATURAN = {State.IDLE: ("start", State.LOAD), State.LOAD: ("load_done", State.EXECUTE),
          State.EXECUTE: ("exec_done", State.DONE), State.DONE: (None, State.IDLE)}


def next_state(state, start=0, load_done=0, exec_done=0):
    if state not in ATURAN:
        return State.IDLE
    tunggu, tujuan = ATURAN[state]
    masukan = {"start": start, "load_done": load_done, "exec_done": exec_done}
    return tujuan if tunggu is None or masukan[tunggu] else state


def outputs(state):
    return tuple(int(state is s) for s in (State.LOAD, State.EXECUTE, State.DONE))


def sample_edges(transisi, tepi, awal=0):
    """NB3-001: transisi = [(waktu, nilai)] terurut; hasil = nilai yang tertangkap pada tiap tepi."""
    hasil = []
    for t in tepi:
        nilai = awal
        for waktu, v in transisi:
            if waktu < t:
                nilai = v
        hasil.append(nilai)
    return hasil


def register_step(q, d, enable, reset=0):
    return 0 if reset else (d if enable else q)


def counter_step(q, enable, width, reset=0):
    return 0 if reset else (q + int(bool(enable))) % (2 ** width)


# urutan terarah: (reset, start, load_done, exec_done)
TERARAH = [
    (1, 0, 0, 0), (0, 0, 0, 0), (0, 0, 1, 1),                 # reset, diam, selesai palsu di IDLE
    (0, 1, 0, 0), (0, 0, 0, 0), (0, 1, 0, 1), (0, 0, 1, 0),   # LOAD tertunda, start berulang diabaikan
    (0, 0, 0, 0), (0, 1, 1, 0), (0, 0, 0, 1),                 # EXECUTE tertunda
    (0, 1, 0, 0), (0, 1, 0, 0),                               # DONE satu siklus, start awal di DONE diabaikan
    (1, 1, 1, 1),                                             # reset dari LOAD
    (0, 1, 0, 0), (0, 0, 1, 0), (1, 0, 0, 1),                 # reset dari EXECUTE
    (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 0, 0),   # reset dari DONE
]


def jejak(seed, n):
    r, state = random.Random(seed), State.IDLE
    acak = [(int(r.random() < .05), r.randrange(2), r.randrange(2), r.randrange(2)) for _ in range(n)]
    for reset, *m in TERARAH + acak:
        lama = state
        state = State.IDLE if reset else next_state(state, *m)
        yield (reset, *m), lama, state, outputs(state)


if __name__ == "__main__":
    kode = {s: i for i, s in enumerate(State)}
    lihat, n = set(), 0
    with open(sys.argv[1], "w", newline="\n") as f:
        for m, lama, baru, (l, x, d) in jejak(int(sys.argv[2]), int(sys.argv[3])):
            f.write("{} {} {} {} ".format(*m) + f"{kode[baru]} {l} {x} {d}\n")
            lihat.add((lama.name, baru.name, m[0]))
            n += 1
    print(f"{n} siklus -> {sys.argv[1]} (seed {sys.argv[2]}); {len(lihat)} pasangan transisi berbeda")
