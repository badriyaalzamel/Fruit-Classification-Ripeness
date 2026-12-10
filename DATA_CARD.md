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

We collected 71 pictures using our phones at supermarkets and at home. There were 51 JPG images and 20 HEIC images.

We converted the images to JPG using Google Colab, nine images could not be opened, so we excluded them for now. We also checked for exact duplicates and found none.

| Description | Count |
|---|---:|
| Collected images | 71 |
| Readable images | 62 |
| Unreadable images | 9 |
| Exact duplicates | 0 |

After checking and labeling the readable pictures, we obtained the following counts:

| Class | Current Images | Planned Test |
|---|---:|---:|
| Apple | 10 | 16 |
| Banana | 18 | 36 |
| Orange | 6 | 16 |
| Mango | 8 | 16 |
| Strawberry | 20 | 16 |
| Total | 62 | 100 |

### Banana Ripeness

| Ripeness | Current Images | Planned Test |
|---|---:|---:|
| Unripe | 0 | 12 |
| Ripe | 15 | 12 |
| Overripe | 0 | 12 |
| Uncertain | 3 | 0 |
| Total | 18 | 36 |

Most of the bananas we collected were ripe. We marked three pictures as uncertain because it was difficult to tell if the dark areas were caused by bruising or overripeness.

We still need more phone pictures, especially unripe and overripe bananas, we also plan to collect at least 50 separate development pictures.

The phone image labels and counts are saved in `phone_labels.csv` and `phone_dataset_statistics.csv`.

The code used for dataset preparation is saved in `01_Dataset_Preparation.ipynb`.

## Labeling and Collection

We used the following rules to label banana ripeness:

- Unripe: mostly green.
- Ripe: mostly yellow with a few brown spots.
- Overripe: many brown spots or large dark patches.

Our labeling guide and example pictures are available in `RIPENESS_LABELING_GUIDE.md`.

We checked the phone pictures and used AI assistance for the initial labels, we will review these labels ourselves before finalizing the dataset.

Some pictures were taken from different angles of the same fruit, so we still need to record specimen IDs, bunch IDs and capture dates.

Two of us will independently label the same 30 development banana pictures and compare our answers.

Agreement (%) = (Number of matching labels / 30) × 100

We randomly selected 30 banana pictures from the BananaID training dataset and labeled them independently. We agreed on 21 pictures out of 30, giving a labeling agreement of 70%. We disagreed on 9 pictures, which shows that some ripeness stages are difficult to distinguish based on appearance alone. The results are saved in `labeling_agreement.csv`.

## Splits

We use the public datasets for training and validation.

Our phone pictures are currently marked as Pending because we are still collecting and checking the data.

Pictures of the same fruit will be kept in the same split. We will also use separate banana bunches for development and testing.

The test pictures will not be used for training, model selection or calibration.

The frozen test list and its SHA-256 hash will be generated once we finish collecting and checking the test pictures.

## Limitations

The public datasets have more controlled backgrounds and lighting compared to our phone pictures.

Some of our phone pictures contain other fruits in the background, and some show the same fruit from different angles.

Our current phone dataset does not have enough pictures for every class, especially for banana ripeness.

Different banana varieties may also look different at the same ripeness stage.

Our ripeness labels are based on the appearance of the banana peel, not whether the banana is safe to eat.

We will make sure we have permission to use the pictures and exclude identifiable people from the final dataset.
