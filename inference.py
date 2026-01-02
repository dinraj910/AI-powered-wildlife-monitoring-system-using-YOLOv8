from ultralytics import YOLO
import cv2
import os

MODEL_PATH = "model/best.pt"
model = YOLO(MODEL_PATH)

CONF_THRESHOLD = 0.4

def run_inference(image_path):
    results = model.predict(image_path, conf=CONF_THRESHOLD)
    img = cv2.imread(image_path)

    counts = {name: 0 for name in model.names.values()}

    for r in results:
        boxes = r.boxes.xyxy.cpu().numpy()
        classes = r.boxes.cls.cpu().numpy().astype(int)
        scores = r.boxes.conf.cpu().numpy()

        for box, cls, score in zip(boxes, classes, scores):
            label = model.names[cls]
            counts[label] += 1

            x1, y1, x2, y2 = map(int, box)
            cv2.rectangle(img, (x1, y1), (x2, y2), (34, 139, 34), 2)
            cv2.putText(
                img,
                f"{label} {score:.2f}",
                (x1, y1 - 8),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (34, 139, 34),
                2
            )

    total_animals = sum(counts.values())

    if total_animals == 0:
        activity = "No Activity"
    elif total_animals <= 2:
        activity = "Low Activity"
    elif total_animals <= 5:
        activity = "Moderate Activity"
    else:
        activity = "High Activity"

    result_path = os.path.join("static/results", os.path.basename(image_path))
    cv2.imwrite(result_path, img)

    summary = {
        "counts": counts,
        "total": total_animals,
        "activity": activity
    }

    return result_path, summary
