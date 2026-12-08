# Fruit Classification and Ripeness Detection
CpE-433 Computer Vision project.

The project uses five fruit classes and three banana ripeness stages. See DATA_CARD.md for the collection plan and current status.

Place public images in data/public/train/<class>/ and data/public/validation/<class>/. Place phone photos in data/phone/development/ and data/phone/test/. Record relative paths and labels in labels.csv. Once the test collection is verified, run `python prepare_test.py` with Python 3.9 or newer to generate the frozen manifest and SHA-256. Review counts and labels before running. Commit both generated files. Do not use test images for training or model selection.

Current status: phone collection and baseline experiments are pending. No results are claimed yet.
