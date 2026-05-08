import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt, QRegularExpression
from PyQt5.QtGui import QRegularExpressionValidator
from depo_sistem import Urun, Siparis, urunler, siparisler, kaydet, yukle

STYLE = """
QWidget { background-color: #1e293b; color: white; font-family: 'Segoe UI', sans-serif; }
QFrame { background-color: #334155; border-radius: 12px; }
QPushButton { background-color: #3b82f6; padding: 10px; border-radius: 8px; color: white; font-weight: bold; border: none; }
QPushButton:hover { background-color: #2563eb; }
QLineEdit, QComboBox { background-color: #0f172a; padding: 8px; border-radius: 6px; color: white; border: 1px solid #475569; }
QTableWidget { background-color: #0f172a; gridline-color: #334155; color: white; border: none; }
QHeaderView::section { background-color: #334155; color: white; padding: 8px; border: none; font-weight: bold; }
"""

class SiparisListePaneli(QWidget):
    def __init__(self, ana_pencere):
        super().__init__()
        self.ana_pencere = ana_pencere
        self.setWindowTitle("Sipariş Kayıtları")
        self.resize(600, 450)
        self.setStyleSheet(STYLE)
        layout = QVBoxLayout()
        self.tablo = QTableWidget()
        self.tablo.setColumnCount(3)
        self.tablo.setHorizontalHeaderLabels(["Sipariş ID", "Ürün Adı", "Adet"])
        self.tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.tablo)
        
        self.btn_sil = QPushButton("SİPARİŞİ SİL VE STOĞU İADE ET")
        self.btn_sil.setStyleSheet("background-color: #ef4444;")
        self.btn_sil.clicked.connect(self.siparis_sil_onayli)
        layout.addWidget(self.btn_sil)
        self.setLayout(layout)
        self.yenile()

    def yenile(self):
        self.tablo.setRowCount(len(siparisler))
        for i, s in enumerate(siparisler):
            self.tablo.setItem(i, 0, QTableWidgetItem(str(s.siparis_id)))
            self.tablo.setItem(i, 1, QTableWidgetItem(s.urun_ad))
            self.tablo.setItem(i, 2, QTableWidgetItem(str(s.adet)))

    def siparis_sil_onayli(self):
        row = self.tablo.currentRow()
        if row != -1:
            onay = QMessageBox.question(self, "Silme Onayı", "Siparişinizi silmek ister misiniz?", 
                                        QMessageBox.Yes | QMessageBox.No)
            if onay == QMessageBox.Yes:
                siparis = siparisler.pop(row)
                urun = next((u for u in urunler if u.urun_id == siparis.urun_id), None)
                if urun:
                    urun.stok += siparis.adet
                kaydet()
                self.yenile()
                self.ana_pencere.tablo_guncelle()
                QMessageBox.information(self, "Bilgi", "Sipariş silindi ve stok iade edildi.")

class StokApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stok Paneli")
        self.resize(1100, 750)
        self.setStyleSheet(STYLE)
        self.rakam_val = QRegularExpressionValidator(QRegularExpression("^[0-9]*$"))

        main_v = QVBoxLayout()
        self.tablo = QTableWidget()
        self.tablo.setColumnCount(5)
        self.tablo.setHorizontalHeaderLabels(["Ürün ID", "Ürün Adı", "Stok", "Fiyat", "Durum"])
        self.tablo.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        main_v.addWidget(self.tablo)

        alt_h = QHBoxLayout()
        sol = QFrame(); sol_l = QVBoxLayout()
        
        self.in_id = QLineEdit()
        self.in_id.setPlaceholderText("Ürün ID (Sadece Rakam, Min 3)")
        self.in_id.setValidator(self.rakam_val)
        
        self.in_ad = QLineEdit()
        self.in_ad.setPlaceholderText("Ürün Adı")
        self.in_ad.textChanged.connect(lambda: self.in_ad.setText(self.in_ad.text().upper()))
        
        self.in_stok = QLineEdit()
        self.in_stok.setPlaceholderText("Stok")
        self.in_stok.setValidator(self.rakam_val)
        
        self.in_fiyat = QLineEdit()
        self.in_fiyat.setPlaceholderText("Fiyat")
        
        btn_ekle = QPushButton("Ürün Ekle")
        btn_ekle.clicked.connect(self.urun_ekle)
        
        btn_gun = QPushButton("Ürün Güncelle")
        btn_gun.clicked.connect(self.urun_guncelle)
        
        btn_sil = QPushButton("Ürün Sil")
        btn_sil.clicked.connect(self.urun_sil)
        
        for w in [self.in_id, self.in_ad, self.in_stok, self.in_fiyat, btn_ekle, btn_gun, btn_sil]:
            sol_l.addWidget(w)
        sol.setLayout(sol_l)

        sag = QFrame(); sag_l = QVBoxLayout()
        self.combo = QComboBox()
        self.in_adet = QLineEdit()
        self.in_adet.setPlaceholderText("Adet")
        self.in_adet.setValidator(self.rakam_val)
        
        btn_kaydet = QPushButton("Sipariş Kaydet")
        btn_kaydet.clicked.connect(self.siparis_ver)
        
        btn_liste = QPushButton("Sipariş Listesi")
        btn_liste.clicked.connect(self.liste_ac)
        
        for w in [self.combo, self.in_adet, btn_kaydet, btn_liste]:
            sag_l.addWidget(w)
        sag.setLayout(sag_l)

        alt_h.addWidget(sol)
        alt_h.addWidget(sag)
        main_v.addLayout(alt_h)
        self.setLayout(main_v)
        yukle()
        self.tablo_guncelle()

    def tablo_guncelle(self):
        self.tablo.setRowCount(len(urunler))
        self.combo.clear()
        for i, u in enumerate(urunler):
            self.tablo.setItem(i, 0, QTableWidgetItem(str(u.urun_id)))
            self.tablo.setItem(i, 1, QTableWidgetItem(u.ad))
            self.tablo.setItem(i, 2, QTableWidgetItem(str(u.stok)))
            self.tablo.setItem(i, 3, QTableWidgetItem(f"{u.fiyat} ₺"))
            durum = "✔" if u.stok > 30 else ("⚠" if u.stok > 10 else "❌")
            self.tablo.setItem(i, 4, QTableWidgetItem(durum))
            self.combo.addItem(u.ad)

    def urun_ekle(self):
        u_id = self.in_id.text().strip()
        ad = self.in_ad.text().strip()
        stok = self.in_stok.text().strip()
        fiyat = self.in_fiyat.text().strip()
        
        if not u_id or not ad or not stok or not fiyat:
            QMessageBox.warning(self, "Hata", "Lütfen tüm alanları doldurun!")
            return
        
        if len(u_id) < 3:
            QMessageBox.warning(self, "Hata", "Ürün ID en az 3 rakamdan oluşmalıdır!")
            return

        if stok == "0":
            QMessageBox.warning(self, "Hata", "Stok 0 girilemez!")
            return

        if any(u.urun_id == u_id for u in urunler):
            QMessageBox.warning(self, "Hata", f"'{u_id}' ID'li ürün zaten mevcut!")
            return
            
        if any(u.ad == ad for u in urunler):
            QMessageBox.warning(self, "Hata", f"'{ad}' isimli ürün zaten kayıtlı!")
            return
        
        urunler.append(Urun(u_id, ad, int(stok), fiyat))
        kaydet()
        self.tablo_guncelle()
        self.in_id.clear()
        self.in_ad.clear()
        self.in_stok.clear()
        self.in_fiyat.clear()

    def urun_guncelle(self):
        row = self.tablo.currentRow()
        y_stok = self.in_stok.text().strip()
        y_fiyat = self.in_fiyat.text().strip()
        
        if row == -1:
            QMessageBox.warning(self, "Hata", "Lütfen güncellenecek ürünü tablodan seçin!")
            return
            
        if not y_stok or y_stok == "0" or not y_fiyat:
            QMessageBox.warning(self, "Hata", "Lütfen geçerli stok ve fiyat girin!")
            return
            
        urunler[row].stok = int(y_stok)
        urunler[row].fiyat = y_fiyat
        kaydet()
        self.tablo_guncelle()
        self.in_stok.clear()
        self.in_fiyat.clear()

    def urun_sil(self):
        row = self.tablo.currentRow()
        if row != -1:
            onay = QMessageBox.question(self, "Onay", "Ürünü silmek istiyor musunuz?", QMessageBox.Yes|QMessageBox.No)
            if onay == QMessageBox.Yes:
                urunler.pop(row)
                kaydet()
                self.tablo_guncelle()

    def siparis_ver(self):
        adet = self.in_adet.text().strip()
        if not adet or adet == "0":
            QMessageBox.warning(self, "Hata", "Sipariş adedi 0 olamaz!")
            return
            
        idx = self.combo.currentIndex()
        if idx != -1:
            secili_urun = urunler[idx]
            if secili_urun.stok < int(adet):
                QMessageBox.warning(self, "Hata", "Yetersiz stok!")
                return
                
            secili_urun.stok -= int(adet)
            s = Siparis(len(siparisler)+1, secili_urun.urun_id, secili_urun.ad, adet)
            siparisler.append(s)
            kaydet()
            self.tablo_guncelle()
            QMessageBox.information(self, "Bilgi", "Sipariş kaydedildi ve stoktan düşüldü.")
            self.in_adet.clear()

    def liste_ac(self):
        self.w = SiparisListePaneli(self)
        self.w.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StokApp()
    window.show()
    sys.exit(app.exec_())