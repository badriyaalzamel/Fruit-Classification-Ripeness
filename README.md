# Fruit Classification and Ripeness Detection
CpE-433 Computer Vision project.

The project uses five fruit classes and three banana ripeness stages. See DATA_CARD.md for the collection plan and current status.

Place public images in data/public/train/<class>/ and data/public/validation/<class>/. Place phone photos in data/phone/development/ and data/phone/test/. Record relative paths and labels in labels.csv. Once the test collection is verified, run `python prepare_test.py` with Python 3.9 or newer to generate the frozen manifest and SHA-256. Review counts and labels before running. Commit both generated files. Do not use test images for training or model selection.

**Current status:** The majority-class and zero-shot CLIP baselines have been evaluated on the fruit and banana ripeness validation splits. The team’s phone photos are reserved for final testing.

## How to run CLIP baseline: 
Open CpE433_CLIP_new.ipynb in Google Colab. Set TASK = "fruit" and select Runtime → Run all to evaluate fruit classification. Change TASK to "ripeness" and run all cells again to evaluate banana ripeness. The notebook fetches the validation images, prints accuracy and macro-F1, and downloads a scores CSV for each task.
