"""shoot.py NAME [prev] : a picture for one of Volume 2's ads. The work is done by Volume 1's ../../book/ads/shoot.py; only the list of pictures (jobs.py) is new.
AD_WS: folder with the films' workspaces (models/tools/setup_film.py). AD_OUT: where the passes go."""
import os, sys, runpy
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import jobs      # this folder's jobs.py, before Volume 1's is looked up
sys.argv[0] = p = os.path.join(H, '../../book/ads/shoot.py'); runpy.run_path(p, run_name='__main__')
