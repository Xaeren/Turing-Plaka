# 🚗 Turing Makinesi ile Araç Plaka Formatı Tanıyıcı

## 📌 Proje Açıklaması

Bu proje, Turing Makinesi modeli kullanılarak belirli bir araç plaka formatının doğrulanmasını amaçlayan bir simülatördür. Kullanıcıdan alınan plaka girdisi, karakter karakter analiz edilerek belirlenen kurallara uygun olup olmadığı kontrol edilir.

Format:
NNLLNNN


- N → Rakam (0–9)
- L → Büyük harf (A–Z)

Geçerli örnekler:
- 55AB123
- 34TR456
- 06AA789

Geçersiz örnekler:
- 5AB123
- 34A1234
- AB34123
- 55ab123

---

## 🎯 Amaç

Bu projenin amacı:

- Turing Makinesi mantığını uygulamalı olarak öğrenmek
- Durum tabanlı (state-based) doğrulama geliştirmek
- Karakter bazlı analiz yapabilmek
- Deterministik bir tanıyıcı tasarlamak

---

## ⚙️ Özellikler

- ✔ Turing Makinesi simülasyonu
- ✔ NNLLNNN format kontrolü
- ✔ Step-by-step çalışma modu
- ✔ Otomatik çalışma modu (animasyonlu)
- ✔ Gerçek zamanlı durum (state) gösterimi
- ✔ Progress bar ile ilerleme takibi
- ✔ Renkli log sistemi (info / success / error)
- ✔ Modern dark GUI (PySide6)

---

## 🧠 Turing Makinesi Durumları

Makine aşağıdaki durumları kullanır:
q0 → 1. rakam
q1 → 2. rakam
q2 → 1. harf
q3 → 2. harf
q4 → 1. rakam
q5 → 2. rakam
q6 → 3. rakam
q7 - boşluk
ACCEPT → Kabul durumu
REJECT → Red durumu

---

## 🔄 Çalışma Mantığı

1. Kullanıcıdan plaka alınır
2. Girdi banda yerleştirilir
3. Makine soldan sağa karakterleri okur
4. Her karakter için state değişimi yapılır
5. Kurala uymayan durumda **RED**
6. Tüm kurallar sağlanırsa **KABUL**

---

## 🖥️ Arayüz Özellikleri

- Modern dark theme
- Input alanı
- STEP butonu (adım adım çalışma)
- AUTO butonu (otomatik animasyon)
- State göstergesi
- Progress bar (0–7 adım)
- Log ekranı

---

## 📦 Kurulum

### 1. Gereksinimler

```bash
pip install PySide6

---

## 🖥️ Geliştirici
[Ahmet Eren ONAL]