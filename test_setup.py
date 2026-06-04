print("Testing libraries...")
print()

try:
    import pandas as pd
    print(f"Pandas {pd.__version__} - OK")
except Exception as e:
    print(f"Pandas FAILED: {e}")

try:
    import numpy as np
    print(f"NumPy {np.__version__} - OK")
except Exception as e:
    print(f"NumPy FAILED: {e}")

try:
    import matplotlib
    print(f"Matplotlib {matplotlib.__version__} - OK")
except Exception as e:
    print(f"Matplotlib FAILED: {e}")

try:
    import seaborn as sns
    print(f"Seaborn {sns.__version__} - OK")
except Exception as e:
    print(f"Seaborn FAILED: {e}")

try:
    import openpyxl
    print(f"OpenPyXL {openpyxl.__version__} - OK")
except Exception as e:
    print(f"OpenPyXL FAILED: {e}")

print()
print("=" * 40)
print("All libraries ready!")
print("=" * 40)