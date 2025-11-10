import cv2


class VideoReader:
    def __init__(self, src):
        self.cap = cv2.VideoCapture(str(src))

    def read(self):
        ret, frame = self.cap.read()
        return ret, frame

    def release(self):
        self.cap.release()
