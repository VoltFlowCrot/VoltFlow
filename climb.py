import cv2
import numpy as np
import time
from collections import deque

print("CLIMB CAMERA v6.3 - GECE PRO")
print("S:Foto | F:Karala | O:Kaldir | V:Video | A:AI | N:Gece PRO | Q:Cikis")

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_AUTO_EXPOSURE, 3)
cap.set(cv2.CAP_PROP_BRIGHTNESS, 90)
cap.set(cv2.CAP_PROP_GAIN, 100)
cap.set(cv2.CAP_PROP_CONTRAST, 35)
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
print(f"Kamera: {w}x{h}")

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

mode = "normal"
ai_mode = False
gece_mode = False
kayit = False
out = None

# Gece icin son 5 kareyi tut
kares = deque(maxlen=5)

def gece_pro(frame, kares):
    # 1. Gamma ile parlat - beta gibi degil, karanliklari daha cok acar
    # Gamma 0.6 = karanligi ac, parlakligi koru
    look = np.array([((i / 255.0) ** 0.55) * 255 for i in np.arange(256)]).astype("uint8")
    parlak = cv2.LUT(frame, look)
    # 2. 5 kareyi ortala - greni yok et
    kares.append(parlak.astype(np.float32))
    if len(kares) < 5:
        return parlak
    ortalama = np.mean(kares, axis=0).astype(np.uint8)
    # 3. Cok hafif gren temizle
    ortalama = cv2.bilateralFilter(ortalama, 5, 40, 40)
    return ortalama

def ai_portre(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    yuzler = face_cascade.detectMultiScale(gray, 1.1, 5)
    if len(yuzler) == 0:
        return frame
    bulanik = cv2.GaussianBlur(frame, (31, 31), 0)
    mask = np.zeros((frame.shape[0], frame.shape[1]), dtype=np.uint8)
    for (x, y, fw, fh) in yuzler:
        x1 = max(0, x - 30); y1 = max(0, y - 30)
        x2 = min(frame.shape[1], x + fw + 30); y2 = min(frame.shape[0], y + fh + 60)
        cv2.ellipse(mask, ((x1+x2)//2, (y1+y2)//2), ((x2-x1)//2, (y2-y1)//2), 0, 0, 360, 255, -1)
    mask = cv2.GaussianBlur(mask, (51, 51), 0)
    mask_3 = mask.astype(float) / 255.0
    mask_3 = np.stack([mask_3, mask_3, mask_3], axis=2)
    return (frame * mask_3 + bulanik * (1 - mask_3)).astype(np.uint8)

while True:
    ret, frame = cap.read()
    if not ret:
        continue
    frame = cv2.flip(frame, 1)
    goster = frame.copy()
    gh, gw = goster.shape[:2]

    if gece_mode:
        goster = gece_pro(goster, kares)
    else:
        kares.clear()

    if ai_mode:
        goster = ai_portre(goster)

    if mode == "karala":
        gray = cv2.cvtColor(goster, cv2.COLOR_BGR2GRAY)
        yuzler = face_cascade.detectMultiScale(gray, 1.1, 5)
        for (x, y, fw, fh) in yuzler:
            roi = goster[y:y+fh, x:x+fw]
            if roi.size == 0: continue
            roi = cv2.resize(roi, (16, 16))
            roi = cv2.resize(roi, (fw, fh), interpolation=cv2.INTER_NEAREST)
            goster[y:y+fh, x:x+fw] = roi

    if mode == "kaldir":
        cx, cy = gw//2, gh//2
        mask = np.zeros((gh, gw), dtype=np.uint8)
        cv2.rectangle(mask, (cx-80, cy-80), (cx+80, cy+80), 255, -1)
        goster = cv2.inpaint(goster, mask, 5, cv2.INPAINT_TELEA)

    if kayit:
        if out is None:
            isim = f"climb_GECE_{int(time.time())}.mp4" if gece_mode else f"climb_NORMAL_{int(time.time())}.mp4"
            out = cv2.VideoWriter(isim, cv2.VideoWriter_fourcc(*'mp4v'), 30, (gw, gh))
            print(f"KAYIT: {isim}")
        out.write(goster)
        cv2.circle(goster, (30, 30), 12, (0,0,255), -1)
        cv2.putText(goster, "REC", (50, 38), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

    cv2.putText(goster, "S:Foto F:Karala O:Kaldir V:Video A:AI N:Gece PRO Q:Cikis", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,255), 2)
    durum = f"AI: {'Portre' if ai_mode else 'Kapali'} | Gece PRO: {'ACIK' if gece_mode else 'Kapali'} | Mod: {mode}"
    cv2.putText(goster, durum, (10, gh-15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 2)
    cv2.imshow("Climb Camera v6.3", goster)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):
        cv2.imwrite("climb_foto.jpg", goster)
        print("Foto cekildi")
    elif key == ord('f'):
        mode = "karala" if mode != "karala" else "normal"
    elif key == ord('o'):
        mode = "kaldir" if mode != "kaldir" else "normal"
    elif key == ord('a'):
        ai_mode = not ai_mode
    elif key == ord('n'):
        gece_mode = not gece_mode
        kares.clear()
        print("Gece PRO:", "ACIK" if gece_mode else "KAPALI")
    elif key == ord('v'):
        if not kayit:
            kayit = True
        else:
            kayit = False
            if out is not None:
                out.release(); out = None
            print("KAYIT DURDU")

if kayit and out is not None:
    out.release()
cap.release()
cv2.destroyAllWindows()
