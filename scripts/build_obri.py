# -*- coding: utf-8 -*-
"""
FIBA Resmi Basketbol Kuralları Resmi Yorumlar (OBRI)
Türkçe Çeviri, Madde Yapılandırması ve JSON / RAG Kaynakça Oluşturucu

Bu script, 'documents/631FF38F6C494B7EA1F2049454360B66_basketbol-oyun-kurallari-resmi-yorumlar.pdf'
belgesini madde madde, olay olay (Açıklama / Örnek / Yorum) parse ederek hem zengin JSON veri seti
hem de RAG indeksleme dokümanı oluşturur. 2024 ve 2026 madde numarası haritalandırmalarını içerir.
"""

import os
import re
import json
import pypdf

# 2024 -> 2026 Madde Eşleştirme Haritası
MADDE_MAP_2024_TO_2026 = {
    4: {"madde_2026": 4, "baslik": "Takımlar", "en": "Teams"},
    5: {"madde_2026": 5, "baslik": "Oyuncular: Sakatlanma ve yardım", "en": "Players: Injury and assistance"},
    7: {"madde_2026": 7, "baslik": "Başantrenör ve birinci yardımcı antrenör: Görevleri ve yetkileri", "en": "Head coach and first assistant coach: Duties and powers"},
    8: {"madde_2026": 8, "baslik": "Oyun süresi, berabere skor ve uzatma periyotları", "en": "Playing time, tied score and overtime"},
    9: {"madde_2026": 9, "baslik": "Bir çeyreğin, uzatma periyodunun veya oyunun başlaması ve sona ermesi", "en": "Start and end of a quarter, overtime or the game"},
    10: {"madde_2026": 10, "baslik": "Topun durumu", "en": "Status of the ball"},
    12: {"madde_2026": 12, "baslik": "Hava atışı ve sırayla topa sahip olma", "en": "Jump ball and alternating possession"},
    13: {"madde_2026": 13, "baslik": "Topla nasıl oynanır", "en": "How the ball is played"},
    14: {"madde_2026": 14, "baslik": "Topun kontrolü", "en": "Control of the ball"},
    15: {"madde_2026": 15, "baslik": "Atış halindeki oyuncu", "en": "Player in the act of shooting"},
    16: {"madde_2026": 16, "baslik": "Sayı: Ne zaman yapılır ve değeri", "en": "Goal: When made and its value"},
    17: {"madde_2026": 17, "baslik": "Topun oyuna sokulması", "en": "Throw-in"},
    18: {"madde_2026": 18, "baslik": "Mola", "en": "Time-out"},
    19: {"madde_2026": 19, "baslik": "Oyuncu değişikliği", "en": "Substitution"},
    23: {"madde_2026": 23, "baslik": "Saha dışındaki oyuncu ve saha dışındaki top", "en": "Player out-of-bounds and ball out-of-bounds"},
    24: {"madde_2026": 24, "baslik": "Dripling", "en": "Dribbling"},
    25: {"madde_2026": 25, "baslik": "Hatalı yürüme", "en": "Travelling"},
    26: {"madde_2026": 26, "baslik": "3 saniye", "en": "3 seconds"},
    28: {"madde_2026": 28, "baslik": "8 saniye", "en": "8 seconds"},
    29: {"madde_2026": 29, "baslik": "Şut saati", "en": "Shot clock"},
    30: {"madde_2026": 30, "baslik": "Topun geri sahaya dönmesi", "en": "Ball returned to the backcourt"},
    31: {"madde_2026": 31, "baslik": "Sayıya giden topa müdahale ve aksama müdahale", "en": "Goaltending and basket interference"},
    33: {"madde_2026": 33, "baslik": "Temas: Genel ilkeler", "en": "Contact: General principles"},
    34: {"madde_2026": 34, "baslik": "Kişisel faul", "en": "Personal foul"},
    35: {"madde_2026": 35, "baslik": "Karşılıklı faul", "en": "Double foul"},
    36: {"madde_2026": 36, "baslik": "Teknik faul", "en": "Technical foul"},
    37: {"madde_2026": "37 / 38", "baslik": "Oyunun akışını bozan faul / Kasti faul", "en": "Disruptive foul / Flagrant foul (Eski Sportmenlik Dışı Faul)"},
    38: {"madde_2026": 39, "baslik": "Diskalifiye edici faul", "en": "Disqualifying foul"},
    39: {"madde_2026": 40, "baslik": "Kavga", "en": "Fighting"},
    42: {"madde_2026": 43, "baslik": "Özel durumlar", "en": "Special situations"},
    43: {"madde_2026": 44, "baslik": "Serbest atışlar", "en": "Free throws"},
    44: {"madde_2026": 45, "baslik": "Düzeltilebilir hatalar", "en": "Correctable errors"}
}

def clean_pdf_text(pdf_path):
    reader = pypdf.PdfReader(pdf_path)
    raw_text = ""
    for p in range(2, len(reader.pages)):
        raw_text += f"\n<<<PAGE_{p+1}>>>\n" + reader.pages[p].extract_text()

    # Drop headers and footers
    cleaned = re.sub(r'RESMİ YORUMLAR\s*', '', raw_text)
    cleaned = re.sub(r'Haziran\s*2023-v3\.0a\s*TÜRKİYE\s*BASKETBOL\s*FEDERASYONU\s*\d+', '', cleaned)
    cleaned = re.sub(r'<<<PAGE_\d+>>>', '', cleaned)
    return cleaned

def parse_obri():
    pdf_path = "documents/631FF38F6C494B7EA1F2049454360B66_basketbol-oyun-kurallari-resmi-yorumlar.pdf"
    if not os.path.exists(pdf_path):
        print(f"HATA: Dosya bulunamadi: {pdf_path}")
        return

    cleaned = clean_pdf_text(pdf_path)

    # Split by 'Madde X'
    art_splits = re.split(r'\n(?=Madde\s+\d+\s+)', cleaned)

    parsed_articles = []

    for section in art_splits[1:]:
        lines = section.strip().split('\n')
        header = lines[0].strip()
        m = re.match(r'Madde\s+(\d+)\s*(.*)', header)
        if not m:
            continue
        art_no = int(m.group(1))
        art_title = m.group(2).strip().strip('.')

        # If title has typo or missing, lookup from dictionary
        meta = MADDE_MAP_2024_TO_2026.get(art_no, {
            "madde_2026": art_no,
            "baslik": art_title or f"Madde {art_no}",
            "en": f"Article {art_no}"
        })

        body = '\n'.join(lines[1:]).strip()

        # Split cases by 'X-Y'
        case_pattern = re.compile(r'(?m)^(\d+-\d+)\s*(Açıklama|Örnek|Durum)?\s*[:\.]?\s*')
        case_matches = list(case_pattern.finditer(body))

        cases_list = []
        for c_idx, cm in enumerate(case_matches):
            c_code = cm.group(1).strip()
            c_type = cm.group(2).strip() if cm.group(2) else ''
            start = cm.start()
            end = case_matches[c_idx + 1].start() if c_idx + 1 < len(case_matches) else len(body)
            c_text = body[start:end].strip()

            yorum_match = re.search(r'\n\s*(?:Yorum|Karar)\s*:\s*', c_text)
            if yorum_match:
                ornek_part = c_text[:yorum_match.start()].strip()
                yorum_part = c_text[yorum_match.end():].strip()
            else:
                ornek_part = c_text
                yorum_part = ""

            # Clean extra whitespace
            ornek_part = re.sub(r'[ \t]+', ' ', ornek_part)
            yorum_part = re.sub(r'[ \t]+', ' ', yorum_part)

            cases_list.append({
                "olay_kodu": c_code,
                "tur": c_type or ("Örnek" if yorum_part else "Açıklama"),
                "metin": ornek_part,
                "yorum": yorum_part
            })

        parsed_articles.append({
            "madde_no_2024": art_no,
            "madde_no_2026": meta["madde_2026"],
            "madde_adi": meta["baslik"],
            "ingilizce_madde_adi": meta["en"],
            "olay_sayisi": len(cases_list),
            "olaylar": cases_list
        })

    # Save to JSON
    total_cases = sum(len(a["olaylar"]) for a in parsed_articles)
    output_json = {
        "belge_adi": "FIBA Resmi Basketbol Kuralları Resmi Yorumları (OBRI)",
        "ingilizce_belge_adi": "FIBA Official Basketball Rules Interpretations (OBRI)",
        "surum": "Resmi Yorumlar v1.0a / TBF Türkçe Çeviri",
        "aciklama": "Oyun durumları, vaka analizleri (Açıklamalar), örnek olaylar ve resmi hakem yorumları/kararları.",
        "toplam_madde_sayisi": len(parsed_articles),
        "toplam_olay_ve_yorum_sayisi": total_cases,
        "maddeler": parsed_articles
    }

    json_path = "data/fiba_resmi_yorumlar_obri.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(output_json, f, ensure_ascii=False, indent=2)
    print(f"OBRI JSON olusturuldu: {json_path} ({len(parsed_articles)} madde, {total_cases} vaka/yorum)")

    # Build RAG Text document
    rag_lines = []
    rag_lines.append("FIBA RESMİ BASKETBOL KURALLARI RESMİ YORUMLAR (OBRI)")
    rag_lines.append("Kaynak: Türkiye Basketbol Federasyonu & FIBA Resmi Yorumlar\n")

    for a in parsed_articles:
        rag_lines.append("\n=======================================================")
        rag_lines.append(f"MADDE {a['madde_no_2026']} (2024: Madde {a['madde_no_2024']}) - {a['madde_adi'].upper()} RESMİ YORUMLAR")
        rag_lines.append(f"İngilizce: {a['ingilizce_madde_adi']}")
        rag_lines.append("=======================================================\n")

        for c in a["olaylar"]:
            rag_lines.append(f"\n--- {c['olay_kodu']} {c['tur'].upper()} ---")
            rag_lines.append(c["metin"])
            if c["yorum"]:
                rag_lines.append(f"\nYORUM: {c['yorum']}")
            rag_lines.append("")

    rag_path = "data/fiba_resmi_yorumlar_obri_rag.txt"
    with open(rag_path, "w", encoding="utf-8") as f:
        f.write("\n".join(rag_lines))
    print(f"OBRI RAG Kaynakca metni olusturuldu: {rag_path}")

if __name__ == "__main__":
    parse_obri()
