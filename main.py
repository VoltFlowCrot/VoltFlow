import sys, os, platform
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QTextEdit, QLineEdit, QSlider
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont
from datetime import datetime

class Pencere(QWidget):
    def __init__(self, baslik):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint)
        self.setGeometry(280, 140, 640, 430)
        self.setWindowTitle(baslik)
        self.setStyleSheet("background: #f5f5f7; color: #1d1d1f; border-radius: 16px;")
        lay = QVBoxLayout(self)
        lay.addWidget(QLabel(f"<b style='font-size:18px;'>{baslik}</b>"))
        if baslik == "Terminal":
            self.out = QTextEdit(); self.out.setPlainText("FinerOS Terminal\nYardim icin: yardim yaz"); self.out.setStyleSheet("background:#1d1d1f; color:#30d158; font-family: monospace; border-radius:10px;"); lay.addWidget(self.out)
            self.inp = QLineEdit(); self.inp.setPlaceholderText("komut yaz..."); self.inp.returnPressed.connect(self.calistir); lay.addWidget(self.inp)
        elif baslik == "Finder":
            for f, d in [("Belgeler", "12 dosya"),("Indirilenler","8 dosya"),("Masaustu","3 dosya"),("Resimler","45 foto"),("FinerOS Projesi","Projen burada")]:
                row = QHBoxLayout(); row.addWidget(QLabel(f"<b>📁  {f}</b>")); row.addStretch(); row.addWidget(QLabel(d)); lay.addLayout(row)
            b = QPushButton("Gercek Dosyalari Ac"); b.setStyleSheet("background:#0071e3; color:white; border-radius:10px; padding:10px;"); b.clicked.connect(lambda: os.system("xdg-open ~ &")); lay.addWidget(b)
        elif baslik == "Muzik":
            lay.addWidget(QLabel("<b style='font-size:22px;'>🎵  Simdi Caliyor</b>"))
            lay.addWidget(QLabel("<b>Finer Vibes - Mertcan</b>"))
            lay.addWidget(QLabel("▬▬▬▬▬▬▬▬▬▬▬▬▬  1:24 / 3:12"))
            for s in ["🎵  Finer Vibes","🎵  Gece Surusu","🎵  Kod Yazarken","🎵  Lo-Fi Beats"]:
                lay.addWidget(QLabel(f"<b>{s}</b>"))
            lay.addWidget(QLabel("⏮   ⏸   ⏭   🔊"))
        elif baslik == "Notlar":
            e = QTextEdit(); e.setPlainText("Bugun FinerOS'u guzellestirecegim.\n\n- Dock'u cam yap\n- Widget ekle\n- Duvar kagidini degistir"); lay.addWidget(e)
        elif baslik == "Ayarlar":
            lay.addWidget(QLabel(f"Bilgisayar: {platform.node()}\nSistem: {platform.system()}\nFinerOS v5 - macOS Tarzi\n\nDuvar Kagidi: Sonoma Mavisi\nTema: Aydinlik\nRAM Optimizasyonu: ACiK"))
            lay.addWidget(QLabel("FinerOS, macOS kadar guzel olmayi hedefliyor."))
        elif baslik == "FineBit":
            lay.addWidget(QLabel("<b>🌐  FineBit - Senin Tarayicin</b>"))
            lay.addWidget(QLabel("Hizli, izleme yok, Finer icin yapildi."))
            for s in ["YouTube","Google","GitHub","WhatsApp Web"]:
                b = QPushButton(s); b.setStyleSheet("background:white; border-radius:10px; padding:8px;"); lay.addWidget(b)
        lay.addStretch()
    def calistir(self):
        c = self.inp.text().lower(); self.inp.clear()
        if c == "yardim": r = "yardim, merhaba, tarih, sistem"
        elif c == "merhaba": r = "Merhaba Mertcan! FinerOS v5 cok daha guzel!"
        elif c == "tarih": r = datetime.now().strftime("%d %B %Y %H:%M")
        elif c == "sistem": r = f"{platform.system()} - {platform.node()}"
        else: r = f"Bilinmeyen: {c}"
        self.out.append(f"> {c}\n{r}")

class FinerOS(QWidget):
    def __init__(self):
        super().__init__(); self.showFullScreen(); self.pencereler=[]; self.wall=0
        self.walls=["qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 #0a84ff,stop:0.5 #5e5ce6,stop:1 #bf5af2)","qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 #ff9f0a,stop:0.5 #ff375f,stop:1 #7d7aff)","qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 #64d2ff,stop:0.5 #0a84ff,stop:1 #1d1d1f)"]
        self.setStyleSheet(f"background: {self.walls[0]}; color: white;")
        main=QVBoxLayout(self); main.setContentsMargins(0,0,0,0); main.setSpacing(0)
        # UST BAR
        top=QWidget(); top.setFixedHeight(34); top.setStyleSheet("background: rgba(255,255,255,35);")
        tl=QHBoxLayout(top); tl.setContentsMargins(12,0,12,0)
        tl.addWidget(QLabel("<b>  FinerOS</b>   Finder   Dosya   Duzen   Gorunum"))
        tl.addStretch()
        self.clock=QLabel(""); self.clock.setFont(QFont("Arial",11,QFont.Weight.Bold)); tl.addWidget(self.clock)
        tl.addWidget(QLabel("  📶  🔋 %54  🎛️  "))
        main.addWidget(top)
        # ORTA - WIDGET + HOSGELDIN
        mid=QHBoxLayout(); mid.setContentsMargins(20,20,20,0)
        left=QVBoxLayout()
        w1=QWidget(); w1.setFixedSize(230,110); w1.setStyleSheet("background: rgba(255,255,255,55); border-radius:18px;"); l1=QVBoxLayout(w1); l1.addWidget(QLabel("<b>🕒  Saat</b>")); self.bigclock=QLabel(""); self.bigclock.setFont(QFont("Arial",24,QFont.Weight.Bold)); l1.addWidget(self.bigclock); left.addWidget(w1)
        w2=QWidget(); w2.setFixedSize(230,110); w2.setStyleSheet("background: rgba(255,255,255,55); border-radius:18px;"); l2=QVBoxLayout(w2); l2.addWidget(QLabel("<b>📅  Bugun</b>")); l2.addWidget(QLabel(f"{datetime.now().strftime('%d %B %Y')}\nBugun FinerOS gunu!\nHedef: macOS kadar guzel")); left.addWidget(w2)
        w3=QWidget(); w3.setFixedSize(230,90); w3.setStyleSheet("background: rgba(255,255,255,55); border-radius:18px;"); l3=QVBoxLayout(w3); l3.addWidget(QLabel("<b>💻  Sistem</b>")); l3.addWidget(QLabel("RAM: Hafif  |  Cekirdek: Finer\nSurum: v5 - Sonoma Tarzi")); left.addWidget(w3)
        left.addStretch(); mid.addLayout(left)
        center=QVBoxLayout(); center.addStretch(); h=QLabel("FinerOS'e Hos Geldin"); h.setAlignment(Qt.AlignmentFlag.AlignCenter); h.setFont(QFont("Arial",38,QFont.Weight.Bold)); center.addWidget(h)
        s=QLabel("macOS kadar guzel, daha hafif, sana ait."); s.setAlignment(Qt.AlignmentFlag.AlignCenter); s.setFont(QFont("Arial",15)); center.addWidget(s); center.addSpacing(14)
        row=QHBoxLayout(); row.addStretch(); bwall=QPushButton("🎨  Duvar Kagidini Degistir"); bwall.setFixedSize(220,40); bwall.setStyleSheet("background: white; color:black; border-radius:20px; font-weight:bold;"); bwall.clicked.connect(self.degisti); row.addWidget(bwall); row.addStretch(); center.addLayout(row); center.addStretch(); mid.addLayout(center,1)
        # SAG NOT
        right=QVBoxLayout(); w4=QWidget(); w4.setFixedSize(240,200); w4.setStyleSheet("background: rgba(255,255,255,55); border-radius:18px;"); l4=QVBoxLayout(w4); l4.addWidget(QLabel("<b>📝  Hizli Not</b>")); n=QTextEdit(); n.setPlainText("FinerOS v5:\n- Dock cam oldu\n- Widget geldi\n- Artik bos degil"); n.setStyleSheet("background: rgba(255,255,255,200); color:black; border-radius:10px;"); l4.addWidget(n); right.addWidget(w4); right.addStretch(); mid.addLayout(right)
        main.addLayout(mid,1)
        # DOCK - CAM
        dock_wrap=QHBoxLayout(); dock_wrap.setContentsMargins(0,0,0,12); dock_wrap.addStretch()
        dock=QWidget(); dock.setStyleSheet("background: rgba(255,255,255,60); border-radius:24px; border: 1px solid rgba(255,255,255,150);"); dl=QHBoxLayout(dock); dl.setContentsMargins(10,8,10,8)
        for isim, simge in [("Finder","📁"),("FineBit","🌐"),("Notlar","📝"),("Muzik","🎵"),("Terminal","💻"),("Ayarlar","⚙️")]:
            b=QPushButton(simge); b.setFixedSize(62,62); b.setToolTip(isim); b.setStyleSheet("background: rgba(255,255,255,220); border-radius:16px; font-size:28px;"); b.clicked.connect(lambda checked, n=isim: self.ac(n)); dl.addWidget(b)
        dock_wrap.addWidget(dock); dock_wrap.addStretch(); main.addLayout(dock_wrap)
        t=QTimer(self); t.timeout.connect(self.tick); t.start(1000); self.tick()
    def degisti(self):
        self.wall=(self.wall+1)%len(self.walls); self.setStyleSheet(f"background: {self.walls[self.wall]}; color: white;")
    def tick(self):
        n=datetime.now(); self.clock.setText(n.strftime("  %d %b  %H:%M  ")); self.bigclock.setText(n.strftime("%H:%M"))
    def ac(self, isim):
        w=Pencere(isim); self.pencereler.append(w); w.show()

if __name__=="__main__":
    app=QApplication(sys.argv); w=FinerOS(); w.show(); sys.exit(app.exec())
