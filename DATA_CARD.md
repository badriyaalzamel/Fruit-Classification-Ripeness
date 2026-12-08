# Dataset Card

## Project
Fruit Classification and Ripeness Detection using Deep Learning (CpE-433).

## Dataset sources
Fruits-360 is the planned public source for fruit classification. The target is approximately 2,500 images with an 80/20 training and validation split. Exact counts, version and license are pending verification.

## Phone image inventory
| Class | Collected | Planned test |
|---|---:|---:|
| Apple | 0 | 16 |
| Banana | 0 | 36 |
| Orange | 0 | 16 |
| Mango | 0 | 16 |
| Strawberry | 0 | 16 |
| Total | 0 | 100 |

The banana test subset targets 12 images per ripeness stage. At least 50 separate development photos are initially planned, with further banana collection needed.

## Labeling and collection
Unripe: predominantly green. Ripe: predominantly yellow with few brown spots. Overripe: extensive brown spots or patches. Use varied lighting, backgrounds and angles. Record specimen IDs, bunch IDs and capture dates. Remove duplicates, corrupt images and unclear samples. Two members will independently label 30 development banana images to measure agreement.

## Splits
Keep repeated views of each specimen in one split and separate development and test banana bunches. The test set will not be used for model selection, training or calibration. The test manifest and SHA-256 are pending collection.

## Limitations
Controlled public images may not generalize to phone photographs. Ripeness labels describe peel appearance. Obtain collection permissions and exclude identifiable people.
