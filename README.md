# Fruit Classification and Ripeness Detection

CpE-433 Computer Vision Project.

## Project Overview

Our project focuses on classifying five types of fruits and detecting three banana ripeness stages using deep learning.

Fruit classes: Apple, Banana, Orange, Mango and Strawberry.

Banana ripeness stages: Unripe, Ripe and Overripe.

The project is intended to help shoppers and grocery store workers identify fruits and estimate banana ripeness based on their appearance.

## Datasets

We use three sources of images:

- Fruits-360: 2,500 images for fruit classification.
- BananaID: 1,472 images for banana ripeness classification.
- Phone pictures: 108 collected images, with 99 readable images after cleaning.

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

| Task | Accuracy | Macro-F1 |
|---|---:|---:|
| Fruit classification | 82.60% | 82.45% |
| Banana ripeness | 50.35% | 48.42% |

The results are saved in:

- `clip_fruit_validation_scores.csv`
- `clip_ripeness_validation_scores.csv`

## Phone Dataset Preparation

Open `01_Dataset_Preparation.ipynb` in Google Colab and upload `Fruit_Project_Dataset.zip`.

The notebook extracts the images, converts HEIC images to JPG, checks for unreadable images and exact duplicates, and records the initial fruit and ripeness labels.

We collected 37 additional pictures in `New_Phone_Pictures.zip` and combined their labels with the original dataset.

Our current phone dataset contains:

| Fruit | Number of images |
|---|---:|
| Apple | 18 |
| Banana | 28 |
| Orange | 18 |
| Mango | 15 |
| Strawberry | 20 |
| Total | 99 |

The original results are saved in:

- `phone_labels.csv`
- `phone_dataset_statistics.csv`

The updated results are saved in:

- `combined_phone_labels.csv`
- `combined_phone_statistics.csv`

Finding unripe bananas was difficult because most of the bananas available in supermarkets were already ripe. We still need to collect more pictures and verify the labels before finalizing the test set.

## Ripeness Labeling Agreement

Two team members independently labeled the same 30 banana pictures selected from the BananaID training dataset.

We agreed on 21 out of 30 pictures, giving an agreement of 70%. Some pictures were difficult to label because bruising and overripeness can look similar.

The individual labels and comparison results are saved in the repository. The agreement results are available in `labeling_agreement.csv`.

The labeling rules and example pictures are available in `RIPENESS_LABELING_GUIDE.md`.

## Dataset Organization

The planned folder structure is:

- `data/public/train/`
- `data/public/validation/`
- `data/phone/development/`
- `data/phone/test/`

Relative image paths and labels will be recorded in `labels.csv`.

Pictures of the same fruit will be kept in the same split. Separate banana bunches will be used for development and testing.

Once the test collection is complete and verified, we will use `prepare_test.py` to generate the frozen test manifest and SHA-256 hash.

The phone pictures have not been used for training or baseline evaluation. The test images will not be used for training, model selection. The temporary test list and its hash are available in:

- `temporary_test_manifest.csv`
- `temporary_test_sha256.txt`

## Current Status

- Public dataset preparation: Completed.
- Majority-class baseline: Completed.
- Zero-shot CLIP baseline: Completed.
- Phone image collection: 108 collected, 99 readable.
- Initial phone image cleaning and labeling: Completed.
- Ripeness labeling guide: Completed.
- Independent labeling agreement: Completed.
- Additional phone image collection: In progress.
- Temporary test manifest (84 images): Completed.
- Temporary SHA-256 hash: Completed.
- Final frozen test set (100 images): Pending additional collection and verification.

## Next Steps

We plan to complete the phone dataset, verify the labels and freeze the test set before training our final models.

For the final project, we will fine-tune ResNet-18 for both tasks using three random seeds, compare the results with our baselines, perform ablation experiments and use Grad-CAM to understand some of the model's mistakes.

We will also evaluate calibration before and after temperature scaling and prepare a demo using Gradio.

Our target macro-F1 is at least 80% for fruit classification and 70% for banana ripeness classification.
