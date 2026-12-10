# Dataset Card

## Project

Fruit Classification and Ripeness Detection using Deep Learning (CpE-433).

## Dataset Sources

### Fruits-360

We used Fruits-360 for fruit classification. We selected 2,500 images from five fruit classes and divided them into 80% training and 20% validation.

- Source: https://github.com/fruits-360/fruits-360-100x100
- License: CC BY-SA 4.0
- Sampling seed: 42
- Dataset commit: bed1c24ee70de1569272de3882fbde88211c08b5

| Class | Training | Validation | Total |
|---|---:|---:|---:|
| Apple | 400 | 100 | 500 |
| Banana | 400 | 100 | 500 |
| Orange | 400 | 100 | 500 |
| Mango | 400 | 100 | 500 |
| Strawberry | 400 | 100 | 500 |
| Total | 2000 | 500 | 2500 |

### BananaID

Since Fruits-360 does not have ripeness labels, we used BananaID for banana ripeness classification. We removed the Half_Ripe class because our project focuses on three ripeness stages.

- Source: https://huggingface.co/datasets/InriaXagriscienceFM/bananaid_classification
- License: CC BY 4.0
- Original dataset: https://data.mendeley.com/datasets/h6n5srjjyw/1
- DOI: 10.17632/h6n5srjjyw.1
- Authors: Siti Mutrofin, Chastine Fatichah, Anny Yuniarti and Eko Setiawan (2025).

| Class | Training | Validation | Total |
|---|---:|---:|---:|
| Unripe | 324 | 84 | 408 |
| Ripe | 492 | 124 | 616 |
| Overripe | 372 | 76 | 448 |
| Total | 1188 | 284 | 1472 |

We used the Cavendish variety for validation and the other varieties for training.

The labels and dataset information are saved in `fruit_labels.csv`, `ripeness_labels.csv` and `dataset_information.txt`.

## Phone Image Inventory

We collected 108 pictures using our phones at supermarkets and at home. After cleaning the images using Google Colab, nine images could not be opened and were excluded.

| Description | Count |
|---|---:|
| Initially collected images | 71 |
| Additional images | 37 |
| Total collected images | 108 |
| Readable images | 99 |
| Unreadable images | 9 |

After checking and initially labeling the readable pictures, we obtained the following counts:

| Class | Current Images | Planned Test |
|---|---:|---:|
| Apple | 18 | 16 |
| Banana | 28 | 36 |
| Orange | 18 | 16 |
| Mango | 15 | 16 |
| Strawberry | 20 | 16 |
| Total | 99 | 100 |

### Banana Ripeness

| Ripeness | Current Images | Planned Test |
|---|---:|---:|
| Unripe | 0 | 12 |
| Ripe | 15 | 12 |
| Overripe | 9 | 12 |
| Uncertain | 4 | 0 |
| Total | 28 | 36 |

One difficulty we faced was finding unripe bananas in local supermarkets. Most available bananas were already ripe. We plan to collect the remaining pictures before the final evaluation.

Four banana pictures were marked as uncertain because it was difficult to distinguish between bruising and overripeness.

The updated phone image labels and statistics are saved in `combined_phone_labels.csv` and `combined_phone_statistics.csv`.

The code used for dataset preparation is saved in `01_Dataset_Preparation.ipynb`.

## Labeling and Collection

We used the following rules to label banana ripeness:

- Unripe: mostly green.
- Ripe: mostly yellow with a few brown spots.
- Overripe: many brown spots or large dark patches.

Our labeling guide and example pictures are available in `RIPENESS_LABELING_GUIDE.md`.

We used AI assistance for the initial phone image labels. These labels will be reviewed by the team before finalizing the dataset.

Some pictures were taken from different angles of the same fruit, so specimen IDs, bunch IDs and capture dates still need to be verified.

Two team members independently labeled the same 30 banana pictures selected from the BananaID training dataset.

Agreement (%) = (Number of matching labels / 30) × 100

We agreed on 21 pictures out of 30, giving a labeling agreement of 70%. We disagreed on nine pictures, which shows that some ripeness stages are difficult to distinguish based on appearance alone. The results are saved in `labeling_agreement.csv`.

## Splits

We use the public datasets for training and validation.

Our phone pictures are currently marked as Pending because the collection and verification process is not complete.

Pictures of the same fruit will be kept in the same split. Separate banana bunches will be used for development and testing.

The phone pictures have not been used for training, baseline evaluation, model selection or calibration.

The final frozen test list and its SHA-256 hash are pending additional image collection and label verification.

## Limitations

The public datasets have more controlled backgrounds and lighting compared to our phone pictures.

Some phone pictures contain other fruits in the background, and some show the same fruit from different angles.

Our current phone dataset does not have enough pictures for every class, particularly unripe bananas.

Different banana varieties may also look different at the same ripeness stage.

Our ripeness labels are based on the appearance of the banana peel, not whether the banana is safe to eat.

We will make sure we have permission to use the pictures and exclude identifiable people from the final dataset.
