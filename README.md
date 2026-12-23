# PPE Detector

Upload a photo of a work site. The app marks helmets, vests, gloves, boots and goggles, points out what is missing, and gives a report you can download.

![Two workers. The app finds a helmet and vest on one, and marks the other as no_helmet and no_vest.](sample_result.jpg)

**[Try the online demo](https://imran-ppe-detector.streamlit.app/)**. If it is asleep, press the wake-up button and give it a moment. Don't upload private photos.

## Run it on your computer

```
pip install -r requirements.txt
streamlit run app.py
```

Then upload a JPG or PNG. The trained model, `best.pt`, is included.

## How well it works

YOLO11n, trained for 50 epochs on 800 images. These are the results on the dataset's 200 validation images:

| | Precision | Recall | mAP50 |
| --- | --- | --- | --- |
| All 12 classes | 0.89 | 0.69 | 0.76 |
| helmet | 0.92 | 0.78 | 0.84 |
| vest | 0.94 | 0.89 | 0.93 |
| no_helmet | 0.88 | 0.53 | 0.64 |
| no_vest | 0.93 | 0.61 | 0.72 |
| no_goggle | 0.73 | 0.27 | 0.35 |

## Limits

- This is a learning project. It does not replace a safety officer's check.
- It misses about half of the missing helmets in the validation images, and most of the missing goggles. "No issues detected" does not mean the site is safe.
- The best model was picked using the same 200 images, so expect lower results on your own photos.

## Train it again

Open Google Colab, choose a GPU runtime, run `pip install ultralytics`, then the code in `train.py`. Put the new `best.pt` next to `app.py`.

## Credits and licence

- Model and training: [Ultralytics YOLO11](https://github.com/ultralytics/ultralytics), AGPL-3.0. This project is shared under the same licence, see [LICENSE](LICENSE).
- Training data and the sample photo: [Construction-PPE](https://docs.ultralytics.com/datasets/detect/construction-ppe/) by the Ultralytics team, November 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The boxes on the photo were added by this app.
