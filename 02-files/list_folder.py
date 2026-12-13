# Lists every .csv file in the current folder
from pathlib import Path

for path in sorted(Path(".").glob("*.csv")):
    print(path.name)
