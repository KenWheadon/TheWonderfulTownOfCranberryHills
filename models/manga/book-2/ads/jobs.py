"""Volume 2's ad pictures: which finished short, which shot, which moment, and the camera for the ad. Same keys as ../../book/ads/jobs.py."""
quiet = lambda s, S: s.pop('vo', None)      # nobody talks in a print ad
def flat(s, S):
    quiet(s, S)
    for k in ('jets', 'burning', 'whoomp', 'char', 'glow', 'spots', 'gold'): s.pop(k, None)
def noguests(s, S):      # the clerk alone behind her desk
    flat(s, S); s['who'] = {k: v for k, v in s['who'].items() if k == 'h'}; s['cam'] = {**s['cam'], 'focus': (0, .8, 1.5)}
def baker(s, S): flat(s, S); s['who'] = {k: v for k, v in s['who'].items() if k == 'k'}; s['cam'] = {**s['cam'], 'focus': (1.9, 1, 1.6)}
def nana(s, S): quiet(s, S); s['cam'] = {**s['cam'], 'focus': (1.2, 1.6, 1.2)}
def ghosts(s, S): quiet(s, S)
JOBS = {
 # page 168
 'hotel': dict(film='mood-lighting', shot='S19', t=1.0, res=(1068, 570), mk=noguests, cam=dict(at=(-.05, -1.75, 1.50), look=(.0, .8, 1.52), lens=32)),
 'meh': dict(film='business-meh', shot='S02', t=.3, res=(594, 610), mk=quiet, drop=('props',), cam=dict(at=(.10, -1.85, 1.30), look=(.10, .40, 1.22), lens=44)),
 'corner': dict(film='duty-free', shot='S36', t=1.9, res=(1010, 510), mk=nana, drop=('b', 'k', 'n', 'purse', 'cooler', 'scam'), hide=('painted_wooden_bench', 'metal_trash_can'), cam=dict(at=(1.10, -3.3, 1.35), look=(1.35, 3.0, 1.98), lens=27)),
 'pocketmax': dict(film='portable', shot='S03', t=1.6, res=(831, 430), mk=quiet, cam=dict(at=(.05, -2.3, 1.18), look=(0, 0, 1.22), lens=40)),
 'nuggets': dict(film='nugget', shot='S01', t=2.4, res=(831, 430), mk=quiet, cam=dict(at=(.12, -.78, 1.16), look=(.02, .5, 1.125), lens=46)),
 # page 206
 'bakery': dict(film='job-security', shot='S01', t=1.3, res=(831, 450), mk=baker, cam=dict(at=(.75, -4.4, 1.45), look=(.75, 1.2, 1.86), lens=31)),
 'library': dict(film='noise-complaint', dir='film_orig', shot='S12', t=1.9, res=(831, 450), mk=quiet, drop=('hero',), cam=dict(at=(-.55, -1.35, 1.55), look=(.40, 1.3, 1.24), lens=27)),
 'ghosts': dict(film='ghost-toasters', dir='gt', shot='S05', t=1.4, res=(1060, 588), mk=ghosts),
 'oyster': dict(film='noise-complaint', dir='film_orig', shot='S15', t=1.0, res=(1068, 440), mk=quiet, drop=('hero', 'q'), cam=dict(at=(11.45, -2.4, 1.35), look=(11.45, 2.0, 1.95), lens=29)),
 'fire': dict(film='job-security', shot='S02', t=.1, res=(594, 440), mk=flat, cam=dict(at=(.50, 2.72, 1.62), look=(.55, 0, 1.60), lens=34)),
}
