import csv
import shutil
from pathlib import Path

# ==================================
# 1. PROJECT SETTINGS
# ==================================

BASE_DIR = Path(__file__).parent

INPUT_FILE = BASE_DIR / "data" / "PubChem_compound__EGFR_Inhibitor.csv"

INTERMEDIATE_DIR = BASE_DIR / "intermediate_files"
RESULTS_DIR = BASE_DIR / "results"

# ==================================
# 2. CREATE OUTPUT FOLDERS
# ==================================

INTERMEDIATE_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

print("EGFR ANALYSIS PIPELINE STARTED")

# ==================================
# 3. READ DATASET
# ==================================

print("\nStep 1: Reading dataset...")

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {INPUT_FILE}"
    )

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)
    columns = reader.fieldnames

print("Dataset loaded successfully!")
print("Total compounds:", len(rows))

# ==================================
# 4. SAVE INTERMEDIATE FILE
# ==================================

print("\nStep 2: Saving intermediate file...")

intermediate_file = INTERMEDIATE_DIR / "01_dataset_copy.csv"

shutil.copy2(INPUT_FILE, intermediate_file)

print("Intermediate file saved!")

# ==================================

# ==================================
# 7. GENERATE GRAPH
# ==================================

import matplotlib.pyplot as plt

print("\nStep 4: Generating graphs...")

plt.figure(figsize=(6, 4))

plt.bar(["EGFR Compounds"], [len(rows)])

plt.title("Number of EGFR Compounds")
plt.ylabel("Number of Compounds")

plt.savefig(
    BASE_DIR / "plots" / "compound_count.png",
    dpi=300
)

plt.close()

print("Graph saved successfully!")
# 5. SAVE DATASET SUMMARY
# ==================================

print("\nStep 3: Creating dataset summary...")

summary_file = RESULTS_DIR / "dataset_summary.txt"

with open(summary_file, "w", encoding="utf-8") as file:
    file.write("EGFR Dataset Summary\n")
    file.write("====================\n")
    file.write(f"Total compounds: {len(rows)}\n")
    file.write(f"Total columns: {len(columns) if columns else 0}\n")
    file.write(f"Column names: {columns}\n")

print("Summary saved successfully!")

# ==================================
# 6. FINISH
# ==================================

print("\nPIPELINE COMPLETED SUCCESSFULLY!")