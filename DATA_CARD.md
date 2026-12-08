# Dataset Card

## Project

Fruit Classification and Ripeness Detection using Deep Learning (CpE-433).

## Dataset Sources

### Fruits-360

We use Fruits-360 for fruit classification. We selected 2,500 images across five fruit classes with an 80/20 training and validation split.

- Source: https://github.com/fruits-360/fruits-360-100x100
- License: CC BY-SA 4.0
- Sampling seed: 42

| Class | Training | Validation | Total |
|---|---:|---:|---:|
| Apple | 400 | 100 | 500 |
| Banana | 400 | 100 | 500 |
| Orange | 400 | 100 | 500 |
| Mango | 400 | 100 | 500 |
| Strawberry | 400 | 100 | 500 |
| Total | 2000 | 500 | 2500 |

### BananaID

We use BananaID for banana ripeness classification since Fruits-360 does not provide ripeness labels. We excluded the Half_Ripe class to match our three selected classes.

- Source: https://huggingface.co/datasets/InriaXagriscienceFM/bananaid_classification
- License: Pending confirmation.

| Class | Training | Validation | Total |
|---|---:|---:|---:|
| Unripe | 324 | 84 | 408 |
| Ripe | 492 | 124 | 616 |
| Overripe | 372 | 76 | 448 |
| Total | 1188 | 284 | 1472 |

We used the Cavendish variety for validation and the remaining varieties for training.

The dataset labels and additional information are saved in fruit_labels.csv, ripeness_labels.csv and dataset_information.txt.

## Phone Image Inventory

Phone image collection is in progress. Final counts will be updated after cleaning and labeling.

| Class | Planned Test |
|---|---:|
| Apple | 16 |
| Banana | 36 |
| Orange | 16 |
| Mango | 16 |
| Strawberry | 16 |
| Total | 100 |

The banana test subset targets 12 images per ripeness stage. At least 50 separate development photos are planned, with further banana collection needed.

## Labeling and Collection

Unripe: predominantly green.

Ripe: predominantly yellow with few brown spots.

Overripe: many brown spots or dark patches.

Our labeling guide and reference images are available in RIPENESS_LABELING_GUIDE.md.

We use varied lighting, backgrounds and angles. Specimen IDs, bunch IDs and capture dates should be recorded. Duplicate, corrupt and unclear images will be removed.

Two of us will independently label the same 30 development banana images to measure labeling agreement.

## Splits

The public datasets are used for training and validation.

For our phone images, repeated views of each specimen will remain in the same split. Development and test banana bunches will be kept separate.

The frozen test set will not be used for training, model selection or calibration.

The test manifest and SHA-256 hash are pending completion of image collection.

## Limitations

Controlled public images may not generalize to phone photographs. Banana varieties may also differ in appearance at the same ripeness stage.

Ripeness labels describe peel appearance rather than food safety. Collection permissions should be obtained and identifiable people excluded.
