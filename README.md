# Fruit Classification and Ripeness Detection

CpE-433 Computer Vision Project.

## Project Overview

Our project focuses on classifying five types of fruits and detecting three banana ripeness stages using deep learning.

Fruit classes: Apple, Banana, Orange, Mango and Strawberry.

Banana ripeness stages: Unripe, Ripe and Overripe.

## Datasets

We use three sources of images:

- Fruits-360: 2,500 images for fruit classification.
- BananaID: 1,472 images for banana ripeness classification.
- Phone pictures: 71 collected images, with 62 readable images after cleaning.

More information about the datasets, class counts, licenses and labeling process is available in `DATA_CARD.md`.

## How to Run the Majority-Class Baseline

1. Open `02_Majority_Class_Baseline.ipynb` in Google Colab.
2. Upload `fruit_labels.csv` and `ripeness_labels.csv`.
3. Run the imports and baseline evaluation cells.
4. The notebook calculates accuracy and macro-F1 for both tasks.

| Task | Accuracy | Macro-F1 |
|---|---:|---:|
| Fruit classification | 20.00% | 6.67% |
| Banana ripeness | 43.66% | 20.26% |

The results are saved in `majority_baseline_results.csv`.

More instructions are available in `MAJORITY_BASELINE_README.md`.

## How to Run the CLIP Baseline

Open `CpE433_CLIP_new.ipynb` in Google Colab.

Set TASK = "fruit" and select Runtime → Run all to evaluate fruit classification.

Change TASK to "ripeness" and run all cells again to evaluate banana ripeness.

The notebook fetches the validation images, prints accuracy and macro-F1, and downloads a scores CSV for each task.

## Phone Dataset Preparation

Open `01_Dataset_Preparation.ipynb` in Google Colab and upload `Fruit_Project_Dataset.zip`.

The notebook extracts the images, converts HEIC images to JPG, checks for unreadable images and exact duplicates, and records the initial fruit and ripeness labels.

The results are saved in:

- `phone_labels.csv`
- `phone_dataset_statistics.csv`

## Ripeness Labeling Agreement

Two team members independently labeled the same 30 banana pictures selected from the BananaID training dataset.

The individual labels and comparison results are saved in the repository. The agreement results are available in `labeling_agreement.csv`.

The labeling rules and example pictures are available in `RIPENESS_LABELING_GUIDE.md`.

## Dataset Organization

The planned folder structure is:

- `data/public/train/`
- `data/public/validation/`
- `data/phone/development/`
- `data/phone/test/`

Relative image paths and labels will be recorded in `labels.csv`.

Once the test collection is complete and verified, run `python prepare_test.py` using Python 3.9 or newer to generate the frozen test manifest and SHA-256 hash.

The test images will not be used for training, model selection or calibration.

## Current Status

- Public dataset preparation: Completed.
- Majority-class baseline: Completed.
- Zero-shot CLIP baseline: Completed.
- Initial phone dataset cleaning and labeling: Completed.
- Ripeness labeling guide: Completed.
- Independent labeling agreement: Completed.
- Additional phone image collection: In progress.
- Final dataset splitting: Pending.
- Frozen test manifest and SHA-256 hash: Pending.

The public datasets are used for training and validation. Our phone images will be divided into development and final test sets once collection and verification are complete.
