from imutils.video import VideoStream
import cv2

vs = VideoStream(src=0).start()
tracker = cv2.TrackerKCF_create()
frame = vs.read()
initBB = cv2.selectROI("Select Animal to Track", frame, fromCenter=False, showCrosshair=True)
tracker.init(frame, initBB)

while True:
    frame = vs.read()
    (success, box) = tracker.update(frame)

    if success:
        (x, y, w, h) = [int(v) for v in box]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Tracking failed", (100, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 255), 2)

    cv2.imshow("Tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

vs.stop()
cv2.destroyAllWindows()