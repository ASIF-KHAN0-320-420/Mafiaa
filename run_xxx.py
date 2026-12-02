import os
import sys

# Ye line main.py jahan hai, usi folder ko path me daal deti hai
# Chahe wo /sdcard ho ya /data/data/com.termux/...
current_folder = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_folder)

import ZZZZ

# Ab use kar
print("Loaded:", ZZZZ)
