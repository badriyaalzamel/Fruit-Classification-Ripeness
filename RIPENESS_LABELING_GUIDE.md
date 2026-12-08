# Banana Ripeness Labeling Guide

We label our banana images based on the appearance of the peel.

| Class | Description |
|---|---|
| Unripe | Mostly green with little or no yellow. |
| Ripe | Mostly yellow with few or no brown spots. |
| Overripe | Many brown spots or large dark patches. |

We focus on the banana itself rather than the background. Any unclear or blurry images will be reviewed separately.

## Labeling Agreement

To check the consistency of our labels, Badriya and Nademah will label the same 30 banana images independently and compare our answers.

Agreement (%) = (Number of matching labels / 30) × 100

& We will use development images for this step, not test images.
## Reference Images

| Unripe | Ripe | Overripe |
|---|---|---|
| ![Unripe](unripe.jpg) | ![Ripe](ripe.jpg) | ![Overripe](overripe.jpg) |

We selected these examples from our training split of the [BananaID dataset](https://huggingface.co/datasets/InriaXagriscienceFM/bananaid_classification).
