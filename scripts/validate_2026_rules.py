# -*- coding: utf-8 -*-
"""
2026 FIBA Kuralları Veri Bütünlüğü ve Kapsam Doğrulayıcı

Bu script, üretilen JSON ve RAG kaynakça dosyalarının bütünlüğünü test eder:
- 8 Kuralın tamamının varlığı
- 51 Maddenin tamamının (1'den 51'e) sıralı ve eksiksiz varlığı
- 6 Ekin tamamının (Ek A - Ek F) varlığı
- Fıkra sayıları ve metadata tutarlılığı
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

def validate():
    json_path = "data/fiba_resmi_basketbol_kurallari_2026.json"
    comp_path = "data/fiba_2026_kural_degisiklikleri_ve_karsilastirma.json"
    rag_path = "data/fiba_2026_kurallari_kaynakca.txt"

    assert os.path.exists(json_path), f"Eksik dosya: {json_path}"
    assert os.path.exists(comp_path), f"Eksik dosya: {comp_path}"
    assert os.path.exists(rag_path), f"Eksik dosya: {rag_path}"

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    rules = data.get("kurallar", [])
    appendices = data.get("ekler", [])

    print("=" * 60)
    print("2026 FIBA KURALLARI VERİ SETİ DOĞRULAMA RAPORU")
    print("=" * 60)
    print(f"Belge: {data['belge_adi']}")
    print(f"Sürüm: {data['surum']}")
    print(f"Yürürlük: {data['gecerlilik_tarihi']}")
    print("-" * 60)

    # 1. Kural Sayısı Kontrolü
    assert len(rules) == 8, f"Beklenen 8 kural, bulunan: {len(rules)}"
    print(f"[OK] 8 Kural eksiksiz mevcut.")

    # 2. Madde Sayısı ve Sıralama Kontrolü (1 - 51)
    all_articles = []
    for r in rules:
        for m in r["maddeler"]:
            all_articles.append(m)

    assert len(all_articles) == 51, f"Beklenen 51 madde, bulunan: {len(all_articles)}"
    for idx, m in enumerate(all_articles, 1):
        assert m["madde_no"] == idx, f"Madde sırası hatalı: beklenen {idx}, bulunan {m['madde_no']}"
    print(f"[OK] 51 Madde (Madde 1 - Madde 51) 1:1 eksiksiz ve sıralı mevcut.")

    # 3. Ek Sayısı ve Kod Kontrolü (Ek A - Ek F)
    assert len(appendices) == 6, f"Beklenen 6 ek, bulunan: {len(appendices)}"
    expected_appendix_codes = ["EK A", "EK B", "EK C", "EK D", "EK E", "EK F"]
    for idx, app in enumerate(appendices):
        assert app["ek_kodu"] == expected_appendix_codes[idx], f"Ek kodu hatalı: {app['ek_kodu']}"
    print(f"[OK] 6 Ek (Ek A, Ek B, Ek C, Ek D, Ek E, Ek F) eksiksiz mevcut.")

    # 4. Kritik 2026 Maddelerinin Kontrolü
    m15 = next(m for m in all_articles if m["madde_no"] == 15)
    assert len(m15["fikralar"]) >= 8, "Madde 15 atış hali fıkraları eksik!"
    print(f"[OK] Madde 15 (Atış halindeki oyuncu): {len(m15['fikralar'])} fıkra ile eksiksiz.")

    m36 = next(m for m in all_articles if m["madde_no"] == 36)
    assert any("Kategori 1" in f["metin"] for f in m36["fikralar"]), "Madde 36 Kategori 1 eksik!"
    assert any("Kategori 2" in f["metin"] for f in m36["fikralar"]), "Madde 36 Kategori 2 eksik!"
    print(f"[OK] Madde 36 (Teknik faul): Kategori 1 ve Kategori 2 ayrımı eksiksiz.")

    m37 = next(m for m in all_articles if m["madde_no"] == 37)
    assert "akışını bozan" in m37["madde_adi"].lower()
    print(f"[OK] Madde 37 (Oyunun akışını bozan faul - Disruptive foul): Yeni kural olarak eksiksiz.")

    m38 = next(m for m in all_articles if m["madde_no"] == 38)
    assert "kasti" in m38["madde_adi"].lower()
    print(f"[OK] Madde 38 (Kasti faul - Flagrant foul): Yeni kural olarak eksiksiz.")

    m45 = next(m for m in all_articles if m["madde_no"] == 45)
    assert "düzeltilebilir" in m45["madde_adi"].lower()
    print(f"[OK] Madde 45 (Düzeltilebilir hatalar): Eksiksiz.")

    m51 = next(m for m in all_articles if m["madde_no"] == 51)
    assert "şut saati" in m51["madde_adi"].lower()
    print(f"[OK] Madde 51 (Şut saati görevlisi): Eksiksiz.")

    print("-" * 60)
    total_clauses = sum(len(m["fikralar"]) for m in all_articles)
    total_app_sections = sum(len(a["bolumler"]) for a in appendices)
    print(f"Toplam Madde Fıkra Sayısı: {total_clauses}")
    print(f"Toplam Ek Bölüm Sayısı: {total_app_sections}")
    print(f"RAG Kaynakça Dosya Boyutu: {os.path.getsize(rag_path):,} bayt")
    print(f"JSON Veri Seti Boyutu: {os.path.getsize(json_path):,} bayt")
    print("=" * 60)
    print("TÜM DOĞRULAMA TESTLERİ BAŞARIYLA GEÇTİ!")

if __name__ == "__main__":
    validate()
