import runpy
import time
from unittest.mock import patch
import matplotlib.pyplot as plt

inputs = [
    '2', '3', 'a', 'b', 'c',
    '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    '1','2','3',
    
        
]

original_show = plt.show
in_show = False

def auto_close_show(*args, **kwargs):
    global in_show
    if in_show:
        return original_show(*args, **kwargs)
    in_show = True
    try:
        original_show(block=False)
        plt.draw()
        for num in plt.get_fignums():
            plt.figure(num).canvas.flush_events()
        plt.close("all")
    finally:
        in_show = False

with patch("builtins.input", side_effect=inputs), \
     patch("matplotlib.pyplot.show", side_effect=auto_close_show):
    runpy.run_path("RISKUoAlberta.py", run_name="__main__")
