"""ПР6, завдання 2.1: базові операції OpenCV (за прикладом з методички).
Завантаження, перетворення в сірий, межі Canny, бінаризація,
детектування кутів, збереження результатів.
"""
import sys
import cv2
import numpy as np

name = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
img = cv2.imread(name)                      # завантаження зображення
if img is None:
    sys.exit(f"Не вдалося відкрити {name}")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # відтінки сірого
cv2.imwrite("gray_image.jpg", gray)           # збереження у файл

edges = cv2.Canny(img, 100, 300)              # межі (алгоритм Канни)
cv2.imwrite("edges.jpg", edges)

_, im_bw = cv2.threshold(gray, 55, 255, cv2.THRESH_BINARY)  # бінаризація
cv2.imwrite("binary.jpg", im_bw)

corners = cv2.goodFeaturesToTrack(gray, 20, 0.01, 10)  # кути
marked = img.copy()
for x, y in np.int32(corners).reshape(-1, 2):
    cv2.circle(marked, (int(x), int(y)), 5, (0, 0, 255), -1)
cv2.imwrite("corners.jpg", marked)

# показ у вікнах (якщо є графічне середовище)
try:
    for title, im in [("BGR", img), ("Gray", gray), ("Edges", edges),
                      ("Binary", im_bw), ("Corners", marked)]:
        cv2.imshow(title, im)
    cv2.waitKey()
    cv2.destroyAllWindows()
except cv2.error:
    print("Вікна недоступні - результати збережено у файли")
