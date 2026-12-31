import re

class LinScriptInterpreter:
    def __init__(self):
        self.elements = []

    def run(self, code):
        print("--- Lin Script 2D Motoru Başlatılıyor ---")
        
        # HTML tarzı etiketleri ve içindeki özellikleri regex ile yakala
        pattern = r'<(\w+)([^>]*)>'
        matches = re.findall(pattern, code)
        
        for tag_name, attrs_str in matches:
            # Özellikleri (attribute) ayıkla: ozellik="deger"
            attr_pattern = r'(\w+)="([^"]*)"'
            attrs = dict(re.findall(attr_pattern, attrs_str))
            
            # Etiket türüne göre sahneye nesne ekle
            element_info = {"tip": tag_name, "ozellikler": attrs}
            self.elements.append(element_info)
            
            print(f"[{tag_name.upper()}] sahneye eklendi -> {attrs}")

        print(f"\nToplam {len(self.elements)} nesne yüklendi. Sahne hazır kanka!\n")

# Test Edelim
if __name__ == "__main__":
    lin = LinScriptInterpreter()
    
    # Lin Script 2D HTML Tarzı Kodumuz
    lin_kodu = """
    <sahne genislik="800" yukseklik="600" arkaplan="siyah">
        <oyuncu isim="Kanka" x="100" y="200" hiz="5" />
        <kutu renk="kirmizi" x="300" y="400" genislik="50" yukseklik="50" />
        <metin icerik="Lin Script 2D Dunyasi" x="50" y="50" renk="beyaz" />
    </sahne>
    """
    
    lin.run(lin_kodu)
