# EGFR INHIBITOR SCRIPTED ANALYSIS PIPELINE

## 1. Project Objective
To create an automated Python pipeline for analysing EGFR inhibitor compound data.

## 2. Dataset
Dataset: PubChem EGFR Inhibitor Compounds

Total compounds: 21

Format: CSV

## 3. Software Used
- Python
- CSV module
- Matplotlib
- Shutil
- Pathlib

## 4. Project Structure
- data: Contains the original dataset.
- intermediate_files: Stores intermediate dataset files.
- plots: Stores generated graphs.
- results: Stores analysis summary files.
- pipeline.py: Main Python pipeline script.

## 5. How to Run
1. Open Command Prompt.
2. Navigate to the project folder.
3. Run the following command:

python pipeline.py

## 6. Expected Outputs
- 01_dataset_copy.csv
- compound_count.png
- dataset_summery.txt

## 7. Result
The pipeline successfully loaded 21 compounds, saved an intermediate dataset, generated a graph and created a dataset summary.