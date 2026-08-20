# -*- coding: utf-8 -*-
"""
2026 FIBA Resmi Basketbol Kuralları (OBR 2026 v1.1)
Türkçe Çeviri, Madde Yapılandırması ve JSON Kaynakça Oluşturucu

Bu script, 2024 TBF Resmi Kuralları, FIBA OBR 2026 v1.1 ve TBF 2026 Kural Değişiklikleri
şablonunu harmanlayarak 51 Madde ve 6 Ekten oluşan eksiksiz Türkçe kural kümesini üretir.
"""

import os
import json
import re

def get_rules_data():
    rules = [
        # =========================================================================
        # KURAL BİR – OYUN (RULE ONE – THE GAME)
        # =========================================================================
        {
            "kural_no": 1,
            "kural_adi": "Oyun",
            "ingilizce_kural_adi": "The Game",
            "maddeler": [
                {
                    "madde_no": 1,
                    "madde_adi": "Tanımlar",
                    "ingilizce_madde_adi": "Definitions",
                    "2024_karsiligi_madde_no": 1,
                    "2026_degisiklik_durumu": "Güncellendi (1.1 fıkrasına Komiser/Teknik Delege eşitliği resmi olarak eklendi).",
                    "fikralar": [
                        {
                            "fikra_no": "1.1",
                            "baslik": "Basketbol oyunu",
                            "metin": "Basketbol, her biri 5 oyuncudan oluşan 2 takımla oynanır. Her takımın amacı, rakip takımın sepetine sayı yapmak ve diğer takımın sayı yapmasını engellemektir. Oyun hakemler, masa görevlileri ve varsa bir komiser tarafından yönetilir. Kural kitabında 'komiser' olarak belirtilen bütün durumlar aynı zamanda 'teknik delege' görevi için de geçerlidir."
                        },
                        {
                            "fikra_no": "1.2",
                            "baslik": "Oyundaki katılımcılar",
                            "metin": "Oyundaki tüm katılımcılar; masa görevlileri, varsa teknik delege/komiser ve oynama hakkı bulunan tüm takım üyeleri, başantrenörler, yardımcı antrenörler ve takım kafilesi üyeleridir."
                        },
                        {
                            "fikra_no": "1.3",
                            "baslik": "Sepet: Kendi / Rakip",
                            "metin": "Bir takımın hücum ettiği sepet rakibin sepeti, savunduğu sepet ise kendi sepetidir."
                        },
                        {
                            "fikra_no": "1.4",
                            "baslik": "Maçın galibi",
                            "metin": "Oyun süresinin sonunda daha fazla oyun sayısı yapmış olan takım maçın galibi olacaktır."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["tanımlar", "basketbol oyunu", "komiser", "teknik delege", "katılımcılar", "sepet", "galip"]
                }
            ]
        },

        # =========================================================================
        # KURAL İKİ – SAHA VE DONANIM (RULE TWO – COURT AND EQUIPMENT)
        # =========================================================================
        {
            "kural_no": 2,
            "kural_adi": "Saha ve Donanım",
            "ingilizce_kural_adi": "Court and Equipment",
            "maddeler": [
                {
                    "madde_no": 2,
                    "madde_adi": "Saha",
                    "ingilizce_madde_adi": "Court",
                    "2024_karsiligi_madde_no": 2,
                    "2026_degisiklik_durumu": "Güncellendi (2.5 ve saha çizgilerinde renk kontrastı ve esneklik kuralları revize edildi).",
                    "fikralar": [
                        {
                            "fikra_no": "2.1",
                            "baslik": "Oyun sahası",
                            "metin": "Oyun sahası, engellerden arındırılmış, sert bir yüzeye sahip, 28 metre uzunluğunda ve 15 metre genişliğinde olmalıdır; bu ölçümler sınır çizgilerinin iç kenarından ölçülür."
                        },
                        {
                            "fikra_no": "2.2",
                            "baslik": "Geri saha",
                            "metin": "Bir takımın geri sahası, kendi sepetini, arkalığın iç yüzeyini ve bu arkalığın arkasındaki dip çizgi, kenar çizgileri ve orta çizgi ile sınırlanan oyun sahası bölümünü kapsar."
                        },
                        {
                            "fikra_no": "2.3",
                            "baslik": "Ön saha",
                            "metin": "Bir takımın ön sahası, rakibin sepetini, arkalığın iç yüzeyini ve bu arkalığın arkasındaki dip çizgi, kenar çizgileri ve rakip sepete en yakın orta çizginin iç kenarı ile sınırlanan oyun sahası bölümünü kapsar."
                        },
                        {
                            "fikra_no": "2.4",
                            "baslik": "Çizgiler ve boyutlar",
                            "metin": "Tüm çizgiler 5 cm genişliğinde ve aynı renkte (beyaz veya yüksek kontrastlı tek bir renk) çizilmelidir."
                        },
                        {
                            "fikra_no": "2.5",
                            "baslik": "Çizgi ve zemin renkleri esnekliği",
                            "metin": "Tüm çizgiler oyun sahasının ve sınır çizgisinin rengiyle yüksek kontrast oluşturacak şekilde 5 cm genişliğinde, net bir şekilde görülebilen düz bir renkte olmalıdır. Sınır çizgilerinin ve saha işaretlerinin renkleri farklılık gösterebilir; ancak saha kenar çizgileri, dip çizgiler, topu oyuna sokma çizgileri ve takım sıra bölgesi çizgileri aynı renkte olmalıdır. Her iki yarı sahadaki kısıtlamalı alan, serbest atış yarım daireleri, serbest atış çizgileri, 3 sayı çizgileri ve şarjsız yarım daire çizgileri aynı renkte olmalıdır. Orta çizgi ve orta daire, sınır çizgilerinden ve diğer saha işaretlerinden farklı bir renkte olabilir."
                        },
                        {
                            "fikra_no": "2.6",
                            "baslik": "Sınır çizgileri",
                            "metin": "Oyun sahası, dip çizgiler ve kenar çizgilerinden oluşan sınır çizgileri ile belirlenir. Bu çizgiler oyun sahasının bir parçası değildir. Takım sırasındakiler dahil herhangi bir engel, oyun sahasından en az 2 metre uzakta olmalıdır."
                        },
                        {
                            "fikra_no": "2.7",
                            "baslik": "Orta çizgi, orta daire ve serbest atış yarım daireleri",
                            "metin": "Orta çizgi, kenar çizgilerinin orta noktalarından dip çizgilere paralel olarak çizilir ve her iki kenar çizgisinin 0.15 m dışına taşar. Orta çizgi geri sahanın bir parçasıdır. Orta daire sahanın ortasında işaretlenir ve yarıçapı dış kenarından ölçüldüğünde 1.80 m'dir. Serbest atış yarım daireleri 1.80 m yarıçapında olup merkezleri serbest atış çizgilerinin orta noktalarıdır."
                        },
                        {
                            "fikra_no": "2.8",
                            "baslik": "Serbest atış çizgileri, kısıtlamalı alanlar ve serbest atış ribaund yerleri",
                            "metin": "Serbest atış çizgisi, dip çizgiye paralel olarak çizilir. Dış kenarı dip çizginin iç kenarından 5.80 m uzaklıkta olup uzunluğu 3.60 m'dir. Kısıtlamalı alanlar, dip çizgiler, uzatılmış serbest atış çizgileri ve dış kenarları serbest atış çizgilerinin dış kenarlarından başlayıp dip çizgide sona eren çizgilerle sınırlı dikdörtgen alanlardır. Serbest atışlar sırasında oyuncuların kullanacağı serbest atış ribaund yerleri kısıtlamalı alan çizgileri boyunca işaretlenir."
                        },
                        {
                            "fikra_no": "2.9",
                            "baslik": "3 sayı bölgesi",
                            "metin": "Bir takımın 3 sayı bölgesi, rakibin sepetine yakın olan alan hariç, sahanın tüm taban alanıdır. Dip çizgiye dik iki paralel çizgi (kenar çizgisinden 0.90 m) ve rakibin sepetinin tam altındaki noktadan 6.75 m yarıçaplı yayın dış kenarı ile sınırlanır. 3 sayı çizgisi 3 sayı bölgesinin bir parçası değildir."
                        },
                        {
                            "fikra_no": "2.10",
                            "baslik": "Takım sıra bölgeleri",
                            "metin": "Takım sıra bölgeleri, dip çizgiden uzatılan ve en az 2 m uzunluğundaki bir çizgi ile orta çizgiden en az 5 m uzaklıkta kenar çizgisine dik en az 2 m uzunluğundaki başka bir çizgi ile sahanın dışında sınırlanır. Takım sıra bölgesinde başantrenör, yardımcı antrenörler, yedekler, oyun dışı kalmış oyuncular ve takım kafilesi üyeleri için 16 adet oturma yeri bulunmalıdır."
                        },
                        {
                            "fikra_no": "2.11",
                            "baslik": "Topu oyuna sokma çizgileri",
                            "metin": "Sayı masasının karşısındaki kenar çizgisinin dışına, en yakın dip çizginin iç kenarından 8.325 m uzaklıkta (3 sayı çizgisinin tepe noktası hizasında) 0.15 m uzunluğunda 2 çizgi çizilir."
                        },
                        {
                            "fikra_no": "2.12",
                            "baslik": "Şarjsız yarım daire alanları",
                            "metin": "Şarjsız yarım daire alanları, sahada sepet merkezinin doğrudan altındaki noktadan 1.25 m yarıçaplı yarım daire ve dip çizgiye dik iki paralel çizgi ile işaretlenir. Şarjsız yarım daire çizgileri şarjsız yarım daire alanlarının bir parçasıdır."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["oyun sahası", "ölçüler", "sınır çizgileri", "ön saha", "geri saha", "3 sayı çizgisi", "şarjsız yarım daire", "takım sıra bölgesi"]
                },
                {
                    "madde_no": 3,
                    "madde_adi": "Donanım",
                    "ingilizce_madde_adi": "Equipment",
                    "2024_karsiligi_madde_no": 3,
                    "2026_degisiklik_durumu": "Mevcut yapı korundu (FIBA Donanım Kılavuzu referansları güncellendi).",
                    "fikralar": [
                        {
                            "fikra_no": "3.1",
                            "baslik": "Gerekli donanımlar",
                            "metin": "Bir basketbol maçı için aşağıdaki donanımlar gereklidir: Pota üniteleri (arkalıklar, esneyen çemberler ve fileler, koruma dolguları dahil destek yapıları), basketbol topları, oyun saati, sayı panosu (skorboard), şut saati cihazı, molaları ve periyot sonlarını bildiren sesli sinyal donanımları, kronometre, maç kağıdı, oyuncu faul işaretleyicileri (1-5 arası numaralı), takım faul işaretleyicileri, sırayla topa sahip olma oku, oyun zemini ve yeterli aydınlatma."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["donanım", "pota", "top", "oyun saati", "şut saati", "skorboard", "faul göstergeleri"]
                }
            ]
        },

        # =========================================================================
        # KURAL ÜÇ – TAKIMLAR (RULE THREE – TEAMS)
        # =========================================================================
        {
            "kural_no": 3,
            "kural_adi": "Takımlar",
            "ingilizce_kural_adi": "Teams",
            "maddeler": [
                {
                    "madde_no": 4,
                    "madde_adi": "Takımlar",
                    "ingilizce_madde_adi": "Teams",
                    "2024_karsiligi_madde_no": 4,
                    "2026_degisiklik_durumu": "Güncellendi (4.3.1 altında çorapların görünür olma zorunluluğu kaldırıldı, tüm takım için aynı hakim renkte olma şartı korundu).",
                    "fikralar": [
                        {
                            "fikra_no": "4.1",
                            "baslik": "Tanım",
                            "metin": "Bir takım üyesi, organizasyon düzenleyicisinin yönetmeliklerine uygun olarak bir maçta oynamak üzere maç kağıdına yazılma yetkisi aldığında oynama hakkına sahiptir. Bir takım üyesi maç sırasında oyun sahasında bulunmaya yetkili olduğunda ve 5 faul almamış veya diskalifiye edilmemiş olduğunda oynama yetkisine sahiptir."
                        },
                        {
                            "fikra_no": "4.2",
                            "baslik": "Kural",
                            "metin": "Her takım en fazla 12 takım üyesinden, bir başantrenörden ve en fazla 8 takım kafilesi üyesinden (birinci yardımcı antrenör dahil) oluşur. Oyun süresi boyunca sahada her takımdan 5 oyuncu bulunmalı ve bunlar değiştirilebilir."
                        },
                        {
                            "fikra_no": "4.3",
                            "baslik": "Formalar ve çoraplar",
                            "metin": "Tüm oyuncuların formaları şunlardan oluşur: Önü ve arkası aynı hakim renkte formalar (kollu ise dirseğin üzerinde bitmeli, uzun kollu yasaktır; şortun içine sokulmalıdır). Formalarla aynı hakim renkte ve dizin üstünde biten şortlar. Tüm takım üyeleri için aynı hakim renkte çoraplar (çorapların görünür olma zorunluluğu aranmaz ancak göründüğü takdirde aynı hakim renkte olmalıdır). Numaralar formanın önünde (en az 10 cm) ve arkasında (en az 20 cm) net ve kontrast renkte yer almalıdır (0, 00 ve 1-99 arası)."
                        },
                        {
                            "fikra_no": "4.4",
                            "baslik": "Diğer donanımlar",
                            "metin": "Tüm oyuncu donanımları basketbol oyununa uygun ve diğer oyuncular için tehlike oluşturmayacak nitelikte olmalıdır. Baş, kol, bacak koruyucuları ve kompresyon giysileri tüm takım için aynı düz renkte (siyah, beyaz veya formanın hakim renginde) olmalıdır."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["takımlar", "oyuncu sayısı", "formalar", "çoraplar", "numaralar", "donanım"]
                },
                {
                    "madde_no": 5,
                    "madde_adi": "Oyuncular: Sakatlanma ve yardım",
                    "ingilizce_madde_adi": "Players: Injury and assistance",
                    "2024_karsiligi_madde_no": 5,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "5.1",
                            "baslik": "Sakatlanma durumunda hakem müdahalesi",
                            "metin": "Bir oyuncunun sakatlanması durumunda, hakemler oyunu durdurabilir. Top canlıyken sakatlanma olursa, hakemler şut atan takım atışını yapana, topun kontrolünü kaybedene, topu oyunda tutmaktan vazgeçene veya top ölü olana kadar düdük çalmazlar. Sakatlanan oyuncunun derhal korunması gerekiyorsa hakemler oyunu derhal durdurabilir."
                        },
                        {
                            "fikra_no": "5.2",
                            "baslik": "Tedavi ve değişiklik zorunluluğu",
                            "metin": "Sakatlanan oyuncu hemen (yaklaşık 15 saniye içinde) oynamaya devam edemezse veya kendisine tedavi uygulanırsa, takım sahada 5 oyuncudan daha az kalmadıkça değiştirilmelidir."
                        },
                        {
                            "fikra_no": "5.3",
                            "baslik": "Kanamalı oyuncu",
                            "metin": "Oyun sırasında kanayan veya açık yarası olan her oyuncu değiştirilmelidir. Kanama tamamen durdurulmadan ve yara bölgesi kapatılmadan oyuncu sahaya dönemez."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["sakatlanma", "tedavi", "kanama", "oyuncu değişikliği"]
                },
                {
                    "madde_no": 6,
                    "madde_adi": "Kaptan: Görevleri ve yetkileri",
                    "ingilizce_madde_adi": "Captain: Duties and powers",
                    "2024_karsiligi_madde_no": 6,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "6.1",
                            "baslik": "Kaptanın tanımı ve rolü",
                            "metin": "Kaptan (CAP), başantrenörü tarafından sahada takımını temsil etmek üzere belirlenen bir oyuncudur. Top ölü olduğunda ve oyun saati durduğunda bilgi almak amacıyla hakemlerle nazik bir şekilde iletişim kurabilir."
                        },
                        {
                            "fikra_no": "6.2",
                            "baslik": "İtiraz protokolü",
                            "metin": "Kaptan, takımının maçın sonucuna itiraz ettiğini düşünüyorsa, maçın bitiminde derhal başhakeme bildirmeli ve maç kağıdında 'Kaptanın itiraz durumundaki imzası' başlıklı bölümü imzalamalıdır."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["kaptan", "hakemle iletişim", "itiraz", "imza"]
                },
                {
                    "madde_no": 7,
                    "madde_adi": "Başantrenör ve birinci yardımcı antrenör: Görevleri ve yetkileri",
                    "ingilizce_madde_adi": "Head coach and first assistant coach: Duties and powers",
                    "2024_karsiligi_madde_no": 7,
                    "2026_degisiklik_durumu": "Mevcut kural korundu (Başantrenör itiraz hakkı HCC referansları ile).",
                    "fikralar": [
                        {
                            "fikra_no": "7.1",
                            "baslik": "Maç öncesi listeler",
                            "metin": "Maçın planlanan başlama saatinden en az 40 dakika önce, başantrenör veya temsilcisi takım üyelerinin isim ve numaralarını, takım kaptanını, başantrenörü ve birinci yardımcı antrenörü içeren listeyi sayı görevlisine vermelidir. En az 10 dakika önce ilk 5 oyuncuyu işaretleyerek maç kağıdını imzalamalıdır."
                        },
                        {
                            "fikra_no": "7.2",
                            "baslik": "Oyun sırasındaki davranışlar",
                            "metin": "Sadece başantrenör oyun sırasında takım sıra bölgesinde ayakta kalabilir. Oyun süresince oyuncularına sözlü taktikler verebilir. Başantrenör mola veya oyuncu değişikliği talep edebilir ve kuralların izin verdiği durumlarda başantrenör itiraz hakkını (HCC) kullanabilir."
                        },
                        {
                            "fikra_no": "7.3",
                            "baslik": "Yardımcı antrenörün görevi devralması",
                            "metin": "Başantrenör herhangi bir nedenle görevine devam edemezse, birinci yardımcı antrenör başantrenörün tüm görev ve yetkilerini üstlenir."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["başantrenör", "yardımcı antrenör", "maç kağıdı", "mola talebi", "hcc", "takım sırası"]
                }
            ]
        },

        # =========================================================================
        # KURAL DÖRT – OYUN DÜZENLEMELERİ (RULE FOUR – PLAYING REGULATIONS)
        # =========================================================================
        {
            "kural_no": 4,
            "kural_adi": "Oyun Düzenlemeleri",
            "ingilizce_kural_adi": "Playing Regulations",
            "maddeler": [
                {
                    "madde_no": 8,
                    "madde_adi": "Oyun süresi, berabere skor ve uzatma periyotları",
                    "ingilizce_madde_adi": "Playing time, tied score and overtime",
                    "2024_karsiligi_madde_no": 8,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "8.1",
                            "baslik": "Oyun süresi",
                            "metin": "Oyun her biri 10 dakikalık 4 çeyrekten oluşur."
                        },
                        {
                            "fikra_no": "8.2",
                            "baslik": "Oyun araları",
                            "metin": "Maçın planlanan başlama saatinden önce 20 dakikalık bir oyun arası verilir. Birinci ile ikinci çeyrek arasında, üçüncü ile dördüncü çeyrek arasında ve her uzatma devresinden önce 2 dakikalık oyun arası verilir. İkinci ile üçüncü çeyrek arasında 15 dakikalık devre arası verilir."
                        },
                        {
                            "fikra_no": "8.3",
                            "baslik": "Beraberlik ve uzatma",
                            "metin": "Dördüncü çeyreğin oyun süresinin sonunda skor berabere ise, oyun beraberlik bozulana kadar 5'er dakikalık uzatma periyotları ile devam eder."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["oyun süresi", "çeyrek", "devre arası", "uzatma periyodu", "beraberlik"]
                },
                {
                    "madde_no": 9,
                    "madde_adi": "Bir çeyreğin, uzatma periyodunun veya oyunun başlaması ve sona ermesi",
                    "ingilizce_madde_adi": "Start and end of a quarter, overtime or the game",
                    "2024_karsiligi_madde_no": 9,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "9.1",
                            "baslik": "Birinci çeyreğin başlaması",
                            "metin": "Birinci çeyrek, top başhakem tarafından orta dairede hava atışı için elden çıkarıldığında başlar."
                        },
                        {
                            "fikra_no": "9.2",
                            "baslik": "Diğer çeyreklerin başlaması",
                            "metin": "Tüm diğer çeyrekler ve uzatma periyotları, topu oyuna sokacak oyuncunun kullanımına top verildiğinde başlar."
                        },
                        {
                            "fikra_no": "9.3",
                            "baslik": "5 oyuncu kuralı",
                            "metin": "Bir takım sahada oynamaya hazır 5 oyuncusu bulunmadığı takdirde oyuna başlayamaz."
                        },
                        {
                            "fikra_no": "9.4",
                            "baslik": "Sahanın ve sepetlerin seçimi",
                            "metin": "Fikstürde adı ilk yazılan ev sahibi takım kendi takım sırasını ve kendi sepetini seçme hakkına sahiptir. İkinci yarı için takımlar sepetleri değişirler."
                        },
                        {
                            "fikra_no": "9.5",
                            "baslik": "Çeyrek veya uzatmanın sona ermesi",
                            "metin": "Bir çeyrek, uzatma periyodu veya oyun, oyun saatinin sürenin bittiğini bildiren sesli işareti çaldığında sona erer."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["başlama", "sona erme", "hava atışı", "oyun araları", "sepet seçimi"]
                },
                {
                    "madde_no": 10,
                    "madde_adi": "Topun durumu",
                    "ingilizce_madde_adi": "Status of the ball",
                    "2024_karsiligi_madde_no": 10,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "10.1",
                            "baslik": "Topun canlı veya ölü olması",
                            "metin": "Top canlı veya ölü olabilir."
                        },
                        {
                            "fikra_no": "10.2",
                            "baslik": "Topun canlı olduğu durumlar",
                            "metin": "Top: Hava atışı sırasında başhakemin elini terk ettiğinde; Serbest atışta hakem topu serbest atışı kullanacak oyuncunun kullanımına verdiğinde; Topu oyuna sokmada topu oyuna sokacak oyuncunun kullanımına verildiğinde canlı hale gelir."
                        },
                        {
                            "fikra_no": "10.3",
                            "baslik": "Topun ölü olduğu durumlar",
                            "metin": "Top: Sahadan veya serbest atıştan herhangi bir başarılı sayı yapıldığında; Top canlıyken hakem düdük çaldığında; Serbest atıştan sonra başka serbest atışlar varsa; Periyot süresinin bittiğini bildiren oyun saati sinyali çaldığında; Şut saati sinyali çaldığında; Atış halindeki bir oyuncunun attığı top sepete girmeden önce herhangi bir oyuncu tarafından dokunulduğunda ölü hale gelir."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["topun durumu", "canlı top", "ölü top"]
                },
                {
                    "madde_no": 11,
                    "madde_adi": "Bir oyuncunun ve hakemin yeri",
                    "ingilizce_madde_adi": "Location of a player and a referee",
                    "2024_karsiligi_madde_no": 11,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "11.1",
                            "baslik": "Oyuncunun yeri",
                            "metin": "Bir oyuncunun yeri, zemine temas ettiği yere göre belirlenir. Oyuncu havada olduğunda, havaya sıçramadan önce zemine en son temas ettiği yerdeki konumunu korur."
                        },
                        {
                            "fikra_no": "11.2",
                            "baslik": "Hakemin yeri",
                            "metin": "Bir hakemin yeri, zemine temas ettiği yer ile aynı şekilde belirlenir. Top bir hakeme çarptığında, o hakemin temas ettiği yerdeki sahaya çarpmış gibi işlem görür."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["oyuncunun yeri", "hakemin yeri", "havadaki oyuncu"]
                },
                {
                    "madde_no": 12,
                    "madde_adi": "Hava atışı ve sırayla topa sahip olma",
                    "ingilizce_madde_adi": "Jump ball and alternating possession",
                    "2024_karsiligi_madde_no": 12,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "12.1",
                            "baslik": "Hava atışı tanımı",
                            "metin": "Hava atışı, birinci çeyreğin başında başhakemin orta dairede iki rakip oyuncu arasında topu yukarı doğru atmasıyla gerçekleşir."
                        },
                        {
                            "fikra_no": "12.2",
                            "baslik": "Hava atışı prosedürü",
                            "metin": "Her sıçrayan oyuncu, orta çizgiye en yakın ayağıyla orta dairenin kendi sepetine yakın yarısında durmalıdır. Top en yüksek noktasına ulaştıktan sonra sıçrayan oyunculardan en az biri tarafından el ile çelinmelidir. Hiçbir sıçrayan oyuncu topu tutamaz veya top diğer oyunculara ya da zemine temas edene kadar topa ikiden fazla kez dokunamaz."
                        },
                        {
                            "fikra_no": "12.3",
                            "baslik": "Tutulmuş top durumu",
                            "metin": "Bir veya birden fazla rakip oyuncunun bir veya iki elini topun üzerine sıkıca koyması ve kural dışı sertlik olmaksızın hiçbir oyuncunun topun kontrolünü ele geçirememesi durumunda tutulmuş top kararı verilir."
                        },
                        {
                            "fikra_no": "12.4",
                            "baslik": "Sırayla topa sahip olma kuralı",
                            "metin": "Sırayla topa sahip olma, birinci çeyreğin başlangıcındaki hava atışı dışındaki tüm hava atışı durumlarında topun oyuna sokulması yoluyla topun canlandırılması yöntemidir. Sırayla topa sahip olma oku, hava atışından sonra sahada canlı topun kontrolünü kazanamayan takımın hücum ettiği sepet yönünü gösterir."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["hava atışı", "tutulmuş top", "sırayla topa sahip olma", "ok yönü"]
                },
                {
                    "madde_no": 13,
                    "madde_adi": "Topla nasıl oynanır",
                    "ingilizce_madde_adi": "How the ball is played",
                    "2024_karsiligi_madde_no": 13,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "13.1",
                            "baslik": "Kural",
                            "metin": "Basketbol oyunu sırasında top sadece el(ler) ile oynanır ve bu kuralların getirdiği kısıtlamalar dahilinde pas verilebilir, atılabilir, dokunulabilir, yuvarlanabilir veya herhangi bir yöne dripling yapılabilir."
                        },
                        {
                            "fikra_no": "13.2",
                            "baslik": "Kural dışı oynamalar",
                            "metin": "Topla koşmak, kasten topa tekme vurmak veya bacağın herhangi bir kısmı ile bloke etmek ya da yumrukla vurmak ihlaldir. Ancak topun kaza ile bacağa, ayağa temas etmesi veya bacağın kaza ile topa çarpması bir ihlal değildir."
                        }
                    ],
                    "cezalar": ["Top rakip takıma en yakın sınır çizgisinden oyuna sokulmak üzere verilir."],
                    "prosedurler": [],
                    "etiketler": ["topla oynama", "el ile oynama", "kasten tekme vurma", "yumruk"]
                },
                {
                    "madde_no": 14,
                    "madde_adi": "Topun kontrolü",
                    "ingilizce_madde_adi": "Control of the ball",
                    "2024_karsiligi_madde_no": 14,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "14.1",
                            "baslik": "Tanım",
                            "metin": "Takım kontrolü, bir takımın bir oyuncusu sahada canlı bir topu tutarak veya dripling yaparak kontrol ettiğinde ya da top o takımın bir oyuncusunun kullanımına verildiğinde başlar."
                        },
                        {
                            "fikra_no": "14.2",
                            "baslik": "Takım kontrolünün devamı ve sona ermesi",
                            "metin": "Takım kontrolü: O takımın bir oyuncusu canlı bir topu kontrol ettiği sürece; Top takım arkadaşları arasında paslaşıldığı sürece devam eder. Rakip topun kontrolünü kazandığında; Top ölü hale geldiğinde; Top şut veya serbest atış için oyuncunun elinden çıktığında takım kontrolü sona erer."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["topun kontrolü", "takım kontrolü", "kontrolün başlaması", "kontrolün bitmesi"]
                },
                {
                    "madde_no": 15,
                    "madde_adi": "Atış halindeki oyuncu",
                    "ingilizce_madde_adi": "Player in the act of shooting",
                    "2024_karsiligi_madde_no": 15,
                    "2026_degisiklik_durumu": "Önemli Değişiklik (15.1.2 - 15.1.8 ile sıçrayarak/hareketli ve potaya penetrasyon şutları detaylandırıldı; çeyrek/şut saati sonu hariç geri saha atışları atış hali dışına çıkarıldı; pas vermenin atış halini sonlandırması netleştirildi).",
                    "fikralar": [
                        {
                            "fikra_no": "15.1.1",
                            "baslik": "Atış halinin genel tanımı",
                            "metin": "Bir sahadan atış veya serbest atış, topun bir oyuncunun el(ler)inde tutulduğu ve ardından rakibin sepetine doğru havaya fırlatıldığı durumdur."
                        },
                        {
                            "fikra_no": "15.1.2",
                            "baslik": "Sıçrayarak ya da hareketli olarak yapılan atış hali durumu",
                            "metin": "Sıçrayarak ya da hareketli olarak yapılan atış hali durumu: Oyuncunun omuzlarını ve topu rakibinin sepetine doğru yukarıya hareket ettirmesiyle başlar. Top oyuncunun el ya da ellerini terk ettiğinde veya tamamen yeni bir atış hali durumuna başladıysa ve şut atan oyuncunun havada olması durumunda, her iki ayağı zemine temas ettiğinde biter."
                        },
                        {
                            "fikra_no": "15.1.3",
                            "baslik": "Topu potaya doğru sürerken hareket halinde devam eden atış hali durumu",
                            "metin": "Topu potaya doğru sürerken hareket halinde devam eden atış hali durumu: Oyuncu driplingini tamamladıktan ya da havadaki topu yakaladıktan sonra topu kontrolü altına aldığında, top oyuncunun el ya da ellerinde durduğunda ve sayı amacıyla topun el veya ellerini terk etmesinden önceki şut hareketine devam etmesiyle başlar. Top oyuncunun el ya da ellerini terk ettiğinde veya tamamen yeni bir atış haline başlarsa ve şut atan oyuncunun havada olması durumunda her iki ayağı zemine temas ettiğinde sona erer. Atış hali durumunun sürekliliği/devamlılığı genellikle hücum edilen 3 sayı çizgisi ile çember arasında başlayan, oyuncunun driplingini tamamladıktan sonra topu alması veya ilerlerken topu yakalaması ve ardından genellikle yukarı doğru olmak üzere çembere doğru atış hali hareketine devam etmesiyle gerçekleşen takımın ön sahasındaki bir oyuncu hareketidir."
                        },
                        {
                            "fikra_no": "15.1.4",
                            "baslik": "Ön sahada olma zorunluluğu ve istisnalar",
                            "metin": "Bir oyuncunun atış hali durumunda sayılabilmesi için ön sahada olması gereklidir. Çeyreğin veya uzatmanın sona ermesi için oyun saati süresinin dolmasından önceki veya maçın herhangi bir anında şut saati süresinin dolmasından önceki son atış hali durumu sırasında sahanın herhangi bir yerinde bulunmasına istisna tanınır. Bu gibi durumlarda atış hali durumu, oyuncunun topu kontrolüne aldığında ve topun oyuncunun el ya da ellerinde durmasıyla başlar."
                        },
                        {
                            "fikra_no": "15.1.5",
                            "baslik": "Adım sayısı bağlantısı",
                            "metin": "Kurallara uygun olarak atılan adım sayısı ile atış durumu arasında bir bağlantı bulunmamaktadır."
                        },
                        {
                            "fikra_no": "15.1.6",
                            "baslik": "Atış halinde oyuncunun kollarının tutulması",
                            "metin": "Atış hali sırasında oyuncunun kol ya da kolları, sayı yapmasının engellenmesi amacıyla rakibi tarafından tutulabilir. Bu durumda topun, oyuncunun el ya da ellerini terk etmesi şart değildir."
                        },
                        {
                            "fikra_no": "15.1.7",
                            "baslik": "Sıçrayarak/hareketli atışta atış halinin sona ermesi koşulları",
                            "metin": "Bir oyuncu sıçrayarak veya hareket halindeyken atış yaparken kendisine faul yapıldıktan sonra: Topu pas olarak verirse; veya Top çemberden uzaklaşacak şekilde yukarı doğru hareket ettirilirse; veya Topun yukarıya doğru hareketi başladığında oyuncu çembere doğru dönük/karşı karşıya değilse, artık bu oyuncu atış halinde olarak kabul edilemez."
                        },
                        {
                            "fikra_no": "15.1.8",
                            "baslik": "Potaya sürüşte pas verme durumu",
                            "metin": "Bir oyuncu topu potaya doğru sürerken ve atış halindeyken kendisine faul yapıldıktan sonra topu başka bir oyuncuya pas olarak verirse, o oyuncu artık atış halinde olarak kabul edilmez."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["atış hali", "şut", "penetrasyon", "turnike", "sürekli hareket", "pas verme", "ön saha kuralı"]
                },
                {
                    "madde_no": 16,
                    "madde_adi": "Sayı: Ne zaman yapılır ve değeri",
                    "ingilizce_madde_adi": "Goal: When made and its value",
                    "2024_karsiligi_madde_no": 16,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "16.1",
                            "baslik": "Tanım",
                            "metin": "Canlı bir top yukarıdan sepete girdiğinde ve sepetin içinde kaldığında veya fileden tamamen geçtiğinde sayı yapılmış olur."
                        },
                        {
                            "fikra_no": "16.2",
                            "baslik": "Sayıların değeri",
                            "metin": "Serbest atıştan yapılan bir sayı 1 sayı değerindedir. 2 sayılık bölgeden yapılan sahadan atış 2 sayı değerindedir. 3 sayılık bölgeden yapılan sahadan atış 3 sayı değerindedir. Bir oyuncu kaza ile kendi sepetine sayı yaparsa sayı 2 sayı olarak sayılır ve rakip takımın sahadaki kaptanına yazılır. Bir oyuncu bilerek kendi sepetine sayı yaparsa bu bir kural ihlalidir, sayı sayılmaz."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["sayı", "1 sayı", "2 sayı", "3 sayı", "kendi sepetine sayı"]
                },
                {
                    "madde_no": 17,
                    "madde_adi": "Topun oyuna sokulması",
                    "ingilizce_madde_adi": "Throw-in",
                    "2024_karsiligi_madde_no": 17,
                    "2026_degisiklik_durumu": "Mevcut kural korundu (F.3.2 IRS inceleme yetkisi bağlantısıyla).",
                    "fikralar": [
                        {
                            "fikra_no": "17.1",
                            "baslik": "Tanım",
                            "metin": "Topun oyuna sokulması, sınır çizgileri dışındaki oyuna sokan oyuncu tarafından topun oyun sahasına pas olarak atılmasıdır."
                        },
                        {
                            "fikra_no": "17.2",
                            "baslik": "Prosedür",
                            "metin": "Hakem topu oyuna sokacak oyuncuya teslim etmeli veya kullanımına vermelidir. Hakem topu oyuncuya elden verebilir veya sektirerek pas atabilir. Oyuncu top eline geçtiği andan itibaren 5 saniye içinde topu sahaya çıkarmalıdır. Topu oyuna sokma yerinden yana doğru 1 metreden fazla hareket edemez (başarılı bir sayıdan sonra dip çizgiden sokulan toplar hariç)."
                        },
                        {
                            "fikra_no": "17.3",
                            "baslik": "Dördüncü çeyreğin ve uzatmanın son 2 dakikasındaki mola durumu",
                            "metin": "Dördüncü çeyreğin veya uzatma periyodunun son 2:00 dakikasında, geri sahadan topu oyuna sokma hakkına sahip olan takıma mola verildiğinde, başantrenör mola sonrasında topun ön sahadaki topu oyuna sokma çizgisinden mi yoksa geri sahadan mı oyuna sokulacağını seçme hakkına sahiptir."
                        }
                    ],
                    "cezalar": ["İhlal durumunda top rakip takıma aynı noktadan oyuna sokulmak üzere verilir."],
                    "prosedurler": [],
                    "etiketler": ["topun oyuna sokulması", "kenar çizgisi", "dip çizgi", "5 saniye", "son 2 dakika mola tercihi"]
                },
                {
                    "madde_no": 18,
                    "madde_adi": "Mola",
                    "ingilizce_madde_adi": "Time-out",
                    "2024_karsiligi_madde_no": 18,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "18.1",
                            "baslik": "Tanım",
                            "metin": "Mola, bir başantrenörün veya birinci yardımcı antrenörün talebi üzerine oyunun 1 dakikalık durdurulmasıdır."
                        },
                        {
                            "fikra_no": "18.2",
                            "baslik": "Mola hakları",
                            "metin": "Her takıma: Birinci yarıda 2 mola; İkinci yarıda 3 mola (dördüncü çeyreğin son 2:00 dakikasında en fazla 2 mola kullanılabilir); Her uzatma periyodunda 1 mola verilebilir. Kullanılmayan molalar bir sonraki yarıya veya uzatmaya devredilemez."
                        },
                        {
                            "fikra_no": "18.3",
                            "baslik": "Mola fırsatı",
                            "metin": "Mola fırsatı: Top ölü olduğunda, oyun saati durduğunda ve hakem masayla iletişimini bitirdiğinde; Rakip takım başarılı bir sahadan sayı attığında başlar."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["mola", "mola hakkı", "mola fırsatı", "son 2 dakika"]
                },
                {
                    "madde_no": 19,
                    "madde_adi": "Oyuncu değişikliği",
                    "ingilizce_madde_adi": "Substitution",
                    "2024_karsiligi_madde_no": 19,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "19.1",
                            "baslik": "Tanım",
                            "metin": "Oyuncu değişikliği, bir yedeğin sahaya girmesi ve bir oyuncunun saha dışına çıkması için oyunun durdurulmasıdır."
                        },
                        {
                            "fikra_no": "19.2",
                            "baslik": "Değişiklik fırsatı ve prosedürü",
                            "metin": "Yedek oyuncu bizzat sayı masasına giderek değişikliği talep etmeli ve değişiklik sandalyesinde oturmalıdır. Hakem işaret ettiğinde yedek oyuncu derhal sahaya girer. Serbest atış atan oyuncu sakatlanmadıkça, 5 faul almadıkça veya diskalifiye edilmedikçe atışlarını tamamlamadan değiştirilemez."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["oyuncu değişikliği", "yedek oyuncu", "sayı masası", "değişiklik sandalyesi"]
                },
                {
                    "madde_no": 20,
                    "madde_adi": "Hükmen mağlubiyet",
                    "ingilizce_madde_adi": "Game lost by forfeit",
                    "2024_karsiligi_madde_no": 20,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "20.1",
                            "baslik": "Kural",
                            "metin": "Bir takım: Programlanan başlama saatinden 15 dakika sonra sahada bulunmazsa veya sahaya oynamaya hazır 5 oyuncu ile çıkamazsa; Davranışları ile oyunun oynanmasını engellerse; Başhakemin oyuna başlama talimatından sonra oynamayı reddederse maçı hükmen kaybeder."
                        },
                        {
                            "fikra_no": "20.2",
                            "baslik": "Cezası",
                            "metin": "Maç rakip takım tarafından 20-0'lık skorla kazanılır. Hükmen yenilen takım lig sıralamasında 0 puan alır."
                        }
                    ],
                    "cezalar": ["20-0 mağlubiyet ve sıralamada 0 puan."],
                    "prosedurler": [],
                    "etiketler": ["hükmen mağlubiyet", "forfeit", "20-0", "0 puan"]
                },
                {
                    "madde_no": 21,
                    "madde_adi": "Kendiliğinden yenilgi",
                    "ingilizce_madde_adi": "Game lost by default",
                    "2024_karsiligi_madde_no": 21,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "21.1",
                            "baslik": "Kural",
                            "metin": "Bir takım maç sırasında sahada oynayabilecek oyuncu sayısı ikinin altına (1 oyuncuya) düşerse maçı kendiliğinden kaybeder."
                        },
                        {
                            "fikra_no": "21.2",
                            "baslik": "Cezası",
                            "metin": "Eğer maçı kazanan takım önde ise o andaki skor geçerli kalır. Eğer kendiliğinden yenilen takım önde ise skor 2-0 rakip takım lehine tescil edilir. Kendiliğinden yenilen takım lig sıralamasında 1 puan alır."
                        }
                    ],
                    "cezalar": ["Skorun tescili ve sıralamada 1 puan."],
                    "prosedurler": [],
                    "etiketler": ["kendiliğinden yenilgi", "default", "oyuncu eksilmesi", "1 puan"]
                }
            ]
        },

        # =========================================================================
        # KURAL BEŞ – İHLALLER (RULE FIVE – VIOLATIONS)
        # =========================================================================
        {
            "kural_no": 5,
            "kural_adi": "İhlaller",
            "ingilizce_kural_adi": "Violations",
            "maddeler": [
                {
                    "madde_no": 22,
                    "madde_adi": "İhlaller",
                    "ingilizce_madde_adi": "Violations",
                    "2024_karsiligi_madde_no": 22,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "22.1",
                            "baslik": "Tanım",
                            "metin": "İhlal, kurallara aykırı bir davranıştır."
                        },
                        {
                            "fikra_no": "22.2",
                            "baslik": "Cezası",
                            "metin": "Top, kurallarda aksi belirtilmedikçe, ihlalin yapıldığı yere en yakın sınır çizgisinin dışından rakip takıma oyuna sokulmak üzere verilir."
                        }
                    ],
                    "cezalar": ["Top rakip takıma en yakın sınır çizgisinden verilir."],
                    "prosedurler": [],
                    "etiketler": ["ihlaller", "ceza"]
                },
                {
                    "madde_no": 23,
                    "madde_adi": "Saha dışındaki oyuncu ve saha dışındaki top",
                    "ingilizce_madde_adi": "Player out-of-bounds and ball out-of-bounds",
                    "2024_karsiligi_madde_no": 23,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "23.1",
                            "baslik": "Saha dışındaki oyuncu",
                            "metin": "Bir oyuncu, sınır çizgilerinin üzerinde, yukarısında veya dışındaki zemine ya da oyuncular dışındaki herhangi bir nesneye vücudunun herhangi bir kısmı temas ettiğinde saha dışındadır."
                        },
                        {
                            "fikra_no": "23.2",
                            "baslik": "Saha dışındaki top",
                            "metin": "Top: Saha dışındaki bir oyuncuya veya başka bir kişiye; Sınır çizgisinin üzerinde, yukarısında veya dışındaki zemine veya nesneye; Arkalık desteklerine veya arkalığın arka yüzeyine temas ettiğinde saha dışındadır. Topun saha dışına çıkmasına neden olan kişi topa en son dokunan oyuncudur."
                        }
                    ],
                    "cezalar": ["Top rakip takıma oyuna sokulmak üzere verilir."],
                    "prosedurler": [],
                    "etiketler": ["saha dışı", "çizgiye basma", "topun çıkması"]
                },
                {
                    "madde_no": 24,
                    "madde_adi": "Dripling",
                    "ingilizce_madde_adi": "Dribbling",
                    "2024_karsiligi_madde_no": 24,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "24.1",
                            "baslik": "Tanım",
                            "metin": "Dripling, sahada canlı bir topun kontrolünü elinde bulunduran bir oyuncunun topu sektirmesi, yuvarlaması veya fırlatması ve top başka bir oyuncuya temas etmeden önce tekrar dokunması ile gerçekleşir. Bir oyuncunun her iki eliyle aynı anda topa dokunması veya topun bir ya da iki elde dinlenmesine (taşınmasına) izin verilmesi durumunda dripling sona erer."
                        },
                        {
                            "fikra_no": "24.2",
                            "baslik": "İkinci dripling (çift dripling)",
                            "metin": "Bir oyuncu, birinci driplingini tamamladıktan sonra sahadan şut atma, topun bir rakip tarafından çelinmesi veya bir pas/fumble sonucunda kontrolü kaybetmedikçe ikinci bir dripling yapamaz."
                        }
                    ],
                    "cezalar": ["Top rakip takıma en yakın sınır çizgisinden verilir."],
                    "prosedurler": [],
                    "etiketler": ["dripling", "çift dripling", "top taşıma"]
                },
                {
                    "madde_no": 25,
                    "madde_adi": "Hatalı yürüme",
                    "ingilizce_madde_adi": "Travelling",
                    "2024_karsiligi_madde_no": 25,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "25.1",
                            "baslik": "Tanım ve pivot ayağı",
                            "metin": "Hatalı yürüme, sahada canlı bir topu tutan bir oyuncunun kuralların izin verdiği sınırların ötesinde bir veya iki ayağını herhangi bir yönde kural dışı hareket ettirmesidir. Pivot hareketi, canlı bir topu tutan bir oyuncunun aynı ayağını (pivot ayağını) zemindeki temas noktasında sabit tutarak diğer ayağıyla bir veya birden fazla kez herhangi bir yöne adım atmasıdır."
                        },
                        {
                            "fikra_no": "25.2",
                            "baslik": "Pivot ayağının belirlenmesi ve hareket halindeki adım kuralı (Sıfır Adım / Gather Step)",
                            "metin": "Hareket halindeki bir oyuncu topu kontrol altına aldığında (gather): Topu kontrol ettiği anda bir ayağı yerdeyse bu ayak Sıfır Adım (Adım 0) sayılır; ardından basılan ilk ayak Adım 1 (pivot ayağı), sonraki ayak Adım 2 olur. Driplinge başlarken top elden çıkmadan pivot ayağı yerden kaldırılamaz. Şut veya pas verirken pivot ayağı yerden kalkabilir ancak top elden çıkmadan zemine tekrar temas edemez."
                        }
                    ],
                    "cezalar": ["Top rakip takıma en yakın sınır çizgisinden verilir."],
                    "prosedurler": [],
                    "etiketler": ["hatalı yürüme", "steps", "pivot ayağı", "sıfır adım", "gather step"]
                },
                {
                    "madde_no": 26,
                    "madde_adi": "3 saniye",
                    "ingilizce_madde_adi": "3 seconds",
                    "2024_karsiligi_madde_no": 26,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "26.1",
                            "baslik": "Kural",
                            "metin": "Takımı ön sahada canlı bir topun kontrolünü elinde bulundururken ve oyun saati çalışırken, bir oyuncu rakibin kısıtlamalı alanında kesintisiz olarak 3 saniyeden fazla kalamaz."
                        },
                        {
                            "fikra_no": "26.2",
                            "baslik": "İstisnalar",
                            "metin": "Kısıtlamalı alandan çıkmaya çalışan oyuncuya; Kendisi veya takım arkadaşı atış halindeyken ve top oyuncunun elini terk ederken veya terk ettikten hemen sonra alanda bulunan oyuncuya; 3 saniyeden daha az süre kaldıktan sonra şut atmak üzere dripling yapan oyuncuya izin verilir."
                        }
                    ],
                    "cezalar": ["Top rakip takıma en yakın sınır çizgisinden verilir."],
                    "prosedurler": [],
                    "etiketler": ["3 saniye", "kısıtlamalı alan", "boyalı alan"]
                },
                {
                    "madde_no": 27,
                    "madde_adi": "Yakından savunulan oyuncu",
                    "ingilizce_madde_adi": "Closely guarded player",
                    "2024_karsiligi_madde_no": 27,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "27.1",
                            "baslik": "Tanım",
                            "metin": "Sahada canlı bir topu tutan bir oyuncu, bir rakibi tarafından en fazla 1 metre mesafede aktif bir savunma pozisyonunda savunulduğunda yakından savunulan oyuncudur."
                        },
                        {
                            "fikra_no": "27.2",
                            "baslik": "Kural",
                            "metin": "Yakından savunulan bir oyuncu 5 saniye içinde pas vermeli, şut atmalı veya driplinge başlamalıdır."
                        }
                    ],
                    "cezalar": ["Top rakip takıma en yakın sınır çizgisinden verilir."],
                    "prosedurler": [],
                    "etiketler": ["yakından savunulan oyuncu", "5 saniye kuralı", "1 metre"]
                },
                {
                    "madde_no": 28,
                    "madde_adi": "8 saniye",
                    "ingilizce_madde_adi": "8 seconds",
                    "2024_karsiligi_madde_no": 28,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "28.1",
                            "baslik": "Kural",
                            "metin": "Bir oyuncu geri sahasında canlı bir topun kontrolünü kazandığında veya topu geri sahadan oyuna sokarken top geri sahadaki bir oyuncuya temas ettiğinde, o takım 8 saniye içinde topun ön sahaya geçmesini sağlamalıdır."
                        },
                        {
                            "fikra_no": "28.2",
                            "baslik": "Topun ön sahaya geçmiş sayılması",
                            "metin": "Top: Hiçbir oyuncu tarafından kontrol edilmiyorken ön sahaya temas ettiğinde; Her iki ayağı tamamen ön sahada olan bir hücum oyuncusuna temas ettiğinde; Geri sahasında bir kısmı olan bir savunma oyuncusuna temas ettiğinde; Ön sahasında bulunan bir hakeme temas ettiğinde; Dripling sırasında dripling yapan oyuncunun her iki ayağı ve top tamamen ön sahaya temas ettiğinde ön sahaya geçmiş sayılır."
                        }
                    ],
                    "cezalar": ["Top rakip takıma ön sahadaki topu oyuna sokma yerinden verilir."],
                    "prosedurler": [],
                    "etiketler": ["8 saniye", "geri saha", "ön saha geçişi"]
                },
                {
                    "madde_no": 29,
                    "madde_adi": "Şut saati",
                    "ingilizce_madde_adi": "Shot clock",
                    "2024_karsiligi_madde_no": 29,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "29.1",
                            "baslik": "Kural",
                            "metin": "Bir takım sahada canlı bir topun kontrolünü kazandığında veya top oyuna sokulduğunda, o takım 24 saniye içinde sahadan bir atış denemesi yapmalıdır. Atışın geçerli olması için top şut saati sinyali çalmadan önce oyuncunun elini terk etmeli ve top oyuncunun elini terk ettikten sonra çembere temas etmeli veya sepete girmelidir."
                        },
                        {
                            "fikra_no": "29.2",
                            "baslik": "14 saniyeye resetleme durumları",
                            "metin": "Hücum takımının ön sahadan topu oyuna sokma hakkı kazandığı faul veya ihlallerde, şut saatinde 13 saniye veya daha az süre kalmışsa şut saati 14 saniyeye ayarlanır; 14 saniye veya daha fazla kalmışsa kalan süreden devam eder. Top rakip sepete çarptıktan sonra hücum takımı ribaundı alırsa şut saati 14 saniyeye ayarlanır."
                        }
                    ],
                    "cezalar": ["Top rakip takıma dip çizgiden oyuna sokulmak üzere verilir."],
                    "prosedurler": [],
                    "etiketler": ["şut saati", "24 saniye", "14 saniye", "resetleme", "çembere temas"]
                },
                {
                    "madde_no": 30,
                    "madde_adi": "Topun geri sahaya dönmesi",
                    "ingilizce_madde_adi": "Ball returned to the backcourt",
                    "2024_karsiligi_madde_no": 30,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "30.1",
                            "baslik": "Tanım ve kural",
                            "metin": "Ön sahasında canlı bir topun kontrolünü elinde bulunduran bir takımın oyuncusu, topun kural dışı olarak kendi geri sahasına dönmesine neden olamaz. Top ön sahadaki bir hücum oyuncusu tarafından en son dokunulduktan sonra geri sahaya geçerse ve topa ilk temas eden yine o takımın bir oyuncusu olursa top geri sahaya dönmüş olur."
                        }
                    ],
                    "cezalar": ["Top rakip takıma ön sahasından oyuna sokulmak üzere verilir."],
                    "prosedurler": [],
                    "etiketler": ["geri saha ihlali", "backcourt", "topun geri sahaya dönmesi"]
                },
                {
                    "madde_no": 31,
                    "madde_adi": "Sayıya giden topa müdahale ve aksama müdahale",
                    "ingilizce_madde_adi": "Goaltending and basket interference",
                    "2024_karsiligi_madde_no": 31,
                    "2026_degisiklik_durumu": "Mevcut kural korundu (Ek F.3.2 ve F.3.3 IRS inceleme maddeleriyle entegre).",
                    "fikralar": [
                        {
                            "fikra_no": "31.1",
                            "baslik": "Sayıya giden topa müdahale (Goaltending)",
                            "metin": "Sayıya giden topa müdahale, sahadan bir atış sırasında top tamamen çember seviyesinin üzerindeyken ve inişteyken veya arkalığa çarptıktan sonra bir oyuncunun topa dokunmasıdır."
                        },
                        {
                            "fikra_no": "31.2",
                            "baslik": "Aksama müdahale (Basket interference)",
                            "metin": "Aksama müdahale: Top sepetin içindeyken bir oyuncunun sepete veya topa dokunması; Top çemberin üzerindeyken sepetin altından elini sokarak topa dokunması; Bir savunma veya hücum oyuncusunun çemberi, fileyi veya arkalığı topun sepete girmesini sağlayacak veya engelleyecek şekilde sarsmasıdır."
                        },
                        {
                            "fikra_no": "31.3",
                            "baslik": "Cezası",
                            "metin": "İhlal hücum oyuncusu tarafından yapılırsa sayı sayılmaz ve top rakip takıma serbest atış çizgisi hizasından verilir. İhlal savunma oyuncusu tarafından yapılırsa top girmiş gibi 2 veya 3 sayı kararı verilir."
                        }
                    ],
                    "cezalar": ["Savunma yaparsa sayı verilir, hücum yaparsa sayı iptal edilir."],
                    "prosedurler": [],
                    "etiketler": ["goaltending", "sayıya giden topa müdahale", "aksama müdahale", "basket interference"]
                }
            ]
        },

        # =========================================================================
        # KURAL ALTI – FAULLER (RULE SIX – FOULS)
        # =========================================================================
        {
            "kural_no": 6,
            "kural_adi": "Fauller",
            "ingilizce_kural_adi": "Fouls",
            "maddeler": [
                {
                    "madde_no": 32,
                    "madde_adi": "Fauller",
                    "ingilizce_madde_adi": "Fouls",
                    "2024_karsiligi_madde_no": 32,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "32.1",
                            "baslik": "Tanım",
                            "metin": "Faul, bir rakiple kurallara aykırı kişisel teması ve/veya sportmenlik dışı davranışı içeren bir kural ihlalidir."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["fauller", "tanım", "kişisel temas"]
                },
                {
                    "madde_no": 33,
                    "madde_adi": "Temas: Genel ilkeler",
                    "ingilizce_madde_adi": "Contact: General principles",
                    "2024_karsiligi_madde_no": 33,
                    "2026_degisiklik_durumu": "Güncellendi (33.17 fıkrasına Oyunun Geciktirilmesi uyarısı ve temas ilkeleri eklendi).",
                    "fikralar": [
                        {
                            "fikra_no": "33.1",
                            "baslik": "Silindir prensibi",
                            "metin": "Silindir prensibi, bir oyuncunun sahada işgal ettiği hayali silindir içindeki alan olarak tanımlanır. Önde avuç içleri, arkada kalça ve yanlarda kollar ve bacakların dış kenarları ile sınırlıdır. Oyuncu kollarını ve ellerini göğsünün önünde dikey olarak yukarı uzatabilir."
                        },
                        {
                            "fikra_no": "33.2",
                            "baslik": "Nizami savunma pozisyonu",
                            "metin": "Bir savunma oyuncusu: Rakibine dönük olduğunda ve Her iki ayağı da zeminde nizami pozisyonda olduğunda başlangıçta nizami bir savunma pozisyonu elde etmiştir."
                        },
                        {
                            "fikra_no": "33.3",
                            "baslik": "Topu kontrol eden bir oyuncuyu savunma",
                            "metin": "Topu kontrol eden bir oyuncuyu savunurken zaman ve mesafe unsurları geçerli değildir. Savunma oyuncusu rakibinin önünde nizami savunma pozisyonu alabilir."
                        },
                        {
                            "fikra_no": "33.4",
                            "baslik": "Topu kontrol etmeyen bir oyuncuyu savunma",
                            "metin": "Topsuz bir oyuncuyu savunurken zaman ve mesafe unsurları geçerlidir. Savunma oyuncusu, rakibine durması veya yön değiştirmesi için yeterli zaman ve mesafe bırakmalıdır."
                        },
                        {
                            "fikra_no": "33.5",
                            "baslik": "Havadaki oyuncu",
                            "metin": "Havaya sıçrayan bir oyuncu, sıçradığı noktaya veya kural dışı temas olmaksızın boş bir alana iniş yapma hakkına sahiptir. Bir oyuncunun havadaki bir rakibin altına girmesi sportmenlik dışı/kasti faul olarak değerlendirilebilir."
                        },
                        {
                            "fikra_no": "33.6",
                            "baslik": "Perdeleme: Nizami ve kural dışı",
                            "metin": "Perdeleme, bir oyuncunun topsuz bir rakibin sahada istediği bir pozisyona ulaşmasını engelleme girişimidir. Perdeleyen oyuncu temas anında hareketsiz duruyorsa ve rakibine durması için yeterli mesafe bırakmışsa perdeleme nizamidir."
                        },
                        {
                            "fikra_no": "33.7",
                            "baslik": "Şarj (Hücum faul)",
                            "metin": "Şarj, toplu veya topsuz bir oyuncunun bir rakibin gövdesine doğru iterek veya hareket ederek kural dışı kişisel temas kurmasıdır."
                        },
                        {
                            "fikra_no": "33.8",
                            "baslik": "Blok",
                            "metin": "Blok, toplu veya topsuz bir rakibin ilerlemesini engelleyen kural dışı kişisel temastır."
                        },
                        {
                            "fikra_no": "33.9",
                            "baslik": "Şarjsız yarım daire alanları",
                            "metin": "Potaya doğru penetrasyon yapan hücum oyuncusu havaya sıçradığında ve şut attığında ya da pas verdiğinde, şarjsız yarım daire alanında bulunan savunma oyuncusu ile temas gerçekleşirse, savunma oyuncusu nizami savunma pozisyonunda olsa dahi hücum faul çalınmaz; temas kural dışı olmadıkça hücum faul verilmez."
                        },
                        {
                            "fikra_no": "33.10",
                            "baslik": "Rakibe el(ler) ve/veya kol(lar) ile temas",
                            "metin": "Bir rakibe el(ler) ile dokunmak tek başına faul değildir. Ancak rakibin hareket özgürlüğünü kısıtlayan el kontrolü (handchecking) fauldür."
                        },
                        {
                            "fikra_no": "33.11",
                            "baslik": "Post oyunu",
                            "metin": "Post pozisyonundaki oyuncuların sırt, kalça, kol veya bacakları ile rakiplerini itmesi kural dışıdır."
                        },
                        {
                            "fikra_no": "33.12",
                            "baslik": "Kural dışı arkadan savunma",
                            "metin": "Bir savunma oyuncusunun arkadan rakibine temas kurması fauldür."
                        },
                        {
                            "fikra_no": "33.13",
                            "baslik": "Tutma",
                            "metin": "Tutma, bir rakibin hareket özgürlüğünü engelleyen kural dışı kişisel temastır."
                        },
                        {
                            "fikra_no": "33.14",
                            "baslik": "İtme",
                            "metin": "İtme, bir oyuncunun rakibini vücudunun herhangi bir parçası ile zorla hareket ettirdiği kural dışı kişisel temastır."
                        },
                        {
                            "fikra_no": "33.15",
                            "baslik": "Fake (Aldatma / Flopping)",
                            "metin": "Aldatma (flopping), bir oyuncunun faul kazanmak veya hakemleri yanıltmak amacıyla abartılı hareketler sergilemesidir. İlkinde uyarı verilir, tekrarlarında teknik faul çalınır."
                        },
                        {
                            "fikra_no": "33.16",
                            "baslik": "Oyunun akışını bozan temaslar",
                            "metin": "Oyunun akışını bozan taktiksel ve gereksiz temaslar Madde 37 (Oyunun akışını bozan faul) kapsamında değerlendirilir."
                        },
                        {
                            "fikra_no": "33.17",
                            "baslik": "Oyunun geciktirilmesi",
                            "metin": "Bir oyuncunun başarılı bir sayıdan sonra topa dokunarak topun oyuna sokulmasını geciktirmesi, topu oyuna sokarken sınır çizgisini ihlal etmesi veya oyunun yeniden başlamasını engellemesi oyunun geciktirilmesidir. Takıma bir kez uyarı verilir, tekrarında Kategori 2 teknik faul uygulanır."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["silindir prensibi", "nizami savunma", "şarjsız yarım daire", "şarj", "blok", "perdeleme", "flopping", "oyunun geciktirilmesi"]
                },
                {
                    "madde_no": 34,
                    "madde_adi": "Kişisel faul",
                    "ingilizce_madde_adi": "Personal foul",
                    "2024_karsiligi_madde_no": 34,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "34.1",
                            "baslik": "Tanım",
                            "metin": "Kişisel faul, top canlı veya ölü iken bir oyuncunun bir rakiple kurduğu kural dışı temas faulüdür."
                        },
                        {
                            "fikra_no": "34.2",
                            "baslik": "Cezası",
                            "metin": "Faul faulü yapan oyuncuya kaydedilir. Faul atış halinde olmayan bir oyuncuya yapılırsa top rakip takıma en yakın noktadan oyuna sokulmak üzere verilir (takım faul sınırını aşmışsa 2 serbest atış verilir). Faul atış halindeki bir oyuncuya yapılırsa: Atış başarılıysa sayı geçerli sayılır ve 1 serbest atış verilir; 2 sayılık bölgeden başarısız atışta 2 serbest atış verilir; 3 sayılık bölgeden başarısız atışta 3 serbest atış verilir."
                        }
                    ],
                    "cezalar": ["Oyuncuya kişisel faul yazılır, serbest atışlar veya topu oyuna sokma hakkı uygulanır."],
                    "prosedurler": [],
                    "etiketler": ["kişisel faul", "serbest atış", "atış hali"]
                },
                {
                    "madde_no": 35,
                    "madde_adi": "Karşılıklı faul",
                    "ingilizce_madde_adi": "Double foul",
                    "2024_karsiligi_madde_no": 35,
                    "2026_degisiklik_durumu": "Mevcut kural korundu.",
                    "fikralar": [
                        {
                            "fikra_no": "35.1",
                            "baslik": "Tanım",
                            "metin": "Karşılıklı faul, 2 rakip oyuncunun yaklaşık aynı anda birbirlerine kişisel veya kasti/oyunun akışını bozan faul yaptıkları durumdur."
                        },
                        {
                            "fikra_no": "35.2",
                            "baslik": "Cezası",
                            "metin": "Her iki oyuncuya da faul kaydedilir. Hiçbir serbest atış verilmez ve oyun faul anında topun kontrolüne sahip olan takımın en yakın noktadan topu oyuna sokmasıyla veya hava atışı pozisyonu ile devam eder."
                        }
                    ],
                    "cezalar": ["Her iki oyuncuya faul yazılır, serbest atış verilmez."],
                    "prosedurler": [],
                    "etiketler": ["karşılıklı faul", "çift faul", "eşit ceza iptali"]
                },
                {
                    "madde_no": 36,
                    "madde_adi": "Teknik faul",
                    "ingilizce_madde_adi": "Technical foul",
                    "2024_karsiligi_madde_no": 36,
                    "2026_degisiklik_durumu": "Önemli Değişiklik (Teknik faul Kategori 1 ve Kategori 2 olarak ikiye ayrıldı; Kategori 1 sportmenlik dışı/idari davranışları, Kategori 2 oyun geciktirmeyi kapsar; diskalifiye kombinasyonları güncellendi).",
                    "fikralar": [
                        {
                            "fikra_no": "36.1.1",
                            "baslik": "Davranış kuralları",
                            "metin": "Oyunun düzgün yönetimi, hakemler, masa görevlileri, teknik delege/komiser ve takımların üyeleri arasında tam ve dürüst bir iş birliği gerektirir. Her iki takım da galibiyet elde etmek için elinden gelenin en iyisini yapma hakkına sahiptir, ancak bu sportmenlik ve dürüst oyun (fair play) ruhuna uygun olarak yapılmalıdır."
                        },
                        {
                            "fikra_no": "36.2.1",
                            "baslik": "Kategori 1 teknik faul tanımı",
                            "metin": "Bir oyuncunun, başantrenörün veya takım sırası mensubunun hakemlere, masa görevlilerine veya rakiplere karşı saygısızca iletişim kurması, dokunması, hakaret etmesi, seyircileri tahrik etmesi veya idari prosedürleri kural dışı ihlal etmesi Kategori 1 teknik fauldür."
                        },
                        {
                            "fikra_no": "36.2.2",
                            "baslik": "Kategori 2 teknik faul tanımı (Oyunun geciktirilmesi)",
                            "metin": "Madde 33.17 uyarınca, takım uyarısı verildikten sonra oyunun yeniden başlamasını veya topun oyuna sokulmasını geciktiren eylemler Kategori 2 teknik faul olarak cezalandırılır."
                        },
                        {
                            "fikra_no": "36.2.3",
                            "baslik": "Oyuncunun oyundan diskalifiyesi (GD)",
                            "metin": "Bir oyuncu: 2 adet Kategori 1 teknik faul; veya 2 adet kasti faul (Madde 38); veya 1 adet Kategori 1 teknik faul ve 1 adet kasti faul ile cezalandırıldığında maçın geri kalanından diskalifiye edilir (GD)."
                        },
                        {
                            "fikra_no": "36.2.4",
                            "baslik": "Başantrenörün oyundan diskalifiyesi (GD)",
                            "metin": "Bir başantrenör: Kendi kişisel sportmenlik dışı davranışından dolayı verilen 2 adet Kategori 1 teknik faul ('C'); veya Takım sıra bölgesindeki diğer kişilerin davranışları sonucu hepsi ('B' / 'BD') veya biri ('C') olmak üzere toplam 3 adet Kategori 1 teknik faul ile cezalandırıldığında diskalifiye edilir (GD)."
                        },
                        {
                            "fikra_no": "36.2.5",
                            "baslik": "Diskalifiyeden dolayı ek ceza uygulanmaması",
                            "metin": "Bir oyuncu veya başantrenör 36.2.3 veya 36.2.4 uyarınca diskalifiye edildiğinde, sadece o teknik faulün cezası uygulanır, diskalifiyeden dolayı ek bir serbest atış cezası verilmez."
                        },
                        {
                            "fikra_no": "36.3.1",
                            "baslik": "Faulün kaydı ve takım faulü sayılması",
                            "metin": "Bir oyuncu tarafından yapılan teknik faul (Kategori 1 veya Kategori 2) oyuncunun kendisine yazılır ve takım faullerinden biri sayılır. Takım sıra bölgesindekilere verilen teknik faul başantrenöre yazılır ve takım faulü sayılmaz."
                        },
                        {
                            "fikra_no": "36.3.2",
                            "baslik": "Cezası",
                            "metin": "Rakip takıma 1 serbest atış verilir. Serbest atıştan sonra oyun, teknik faul çalındığı anda topun bulunduğu yere en yakın noktadan veya teknik faul öncesi hak sahibi olan takım tarafından topun oyuna sokulmasıyla devam eder."
                        }
                    ],
                    "cezalar": ["Rakibe 1 serbest atış verilir ve top oyuna sokulur."],
                    "prosedurler": [],
                    "etiketler": ["teknik faul", "kategori 1", "kategori 2", "oyunun geciktirilmesi", "diskalifiye", "c faul", "b faul"]
                },
                {
                    "madde_no": 37,
                    "madde_adi": "Oyunun akışını bozan faul",
                    "ingilizce_madde_adi": "Disruptive foul",
                    "2024_karsiligi_madde_no": "YENİ (2024 Madde 37 Sportmenlik Dışı Faulün taktiksel/hafif boyutu)",
                    "2026_degisiklik_durumu": "2026 YENİ KURAL (Disruptive Foul - Taktiksel geçiş durdurma, süre durdurma ve açık yol temasları buraya alındı; maçtan diskalifiye GD hesabına dahil edilmez!).",
                    "fikralar": [
                        {
                            "fikra_no": "37.1.1",
                            "baslik": "Tanım ve kriterler",
                            "metin": "Oyunun akışını bozan faul, bir oyuncunun rakibiyle kurduğu ve kasti faul düzeyine ulaşmayan ancak oyunun akışını bozan ve rakibini dezavantajlı duruma düşüren kurallara aykırı bir temastır. Kriterler şunlardır: 1) Savunma oyuncusunun hücum takımının hızlı geçiş hücumundaki ilerleyişini durdurmak amacıyla doğrudan topla oynama gayesi olmadan yaptığı gereksiz temas (hücum oyuncusunun atış hali başlayana kadar geçerlidir). 2) Bir çeyreğin veya uzatma süresinin sonunda, oyun saatini ve/veya şut saatini durdurmak amacıyla savunma oyuncusunun doğrudan topla oynama gayesi olmadan sahanın herhangi bir yerinde yaptığı gereksiz temas. 3) Rakibin sepetine doğru ilerleyen bir oyuncuyla rakip sepet arasında başka bir savunma oyuncusu bulunmuyorken (açık yol/clear path), ilerleyen bu oyuncuya arkadan veya yandan yapılan kural dışı temas (oyuncu topun kontrolüne sahipse, kontrolü ele geçirmeye çalışıyorsa veya kendisine pas atılmışsa; atış hali başlayana kadar geçerlidir)."
                        },
                        {
                            "fikra_no": "37.1.2",
                            "baslik": "Hakem değerlendirmesi",
                            "metin": "Hakemler, oyun boyunca oyunun akışını bozan faulleri tutarlı bir şekilde yorumlamalı ve sadece hareketi değerlendirmelidir."
                        },
                        {
                            "fikra_no": "37.2.1",
                            "baslik": "Faulün kaydı",
                            "metin": "Oyunun akışını bozan faul, faulü yapan oyuncunun kendisine yazılır ('DI') ve takım faullerinden birisi olarak sayılır. Bu faul oyundan diskalifiye (GD) birikiminde dikkate alınmaz."
                        },
                        {
                            "fikra_no": "37.2.2",
                            "baslik": "Cezası",
                            "metin": "Faul yapılan oyuncuya serbest atış(lar) verilir ve ardından takımın ön sahasındaki, hakem masasının karşısında bulunan topu oyuna sokma çizgisinden top oyuna sokulur. Serbest atış sayısı: Faul atış halinde olmayan oyuncuya yapılırsa: 2 serbest atış; Faul atış halindeki oyuncuya yapılırsa ve atış başarılıysa: Sayı sayılır ve ayrıca 1 serbest atış; Faul atış halindeki oyuncuya yapılırsa ve atış başarısızsa: 2 veya 3 serbest atış verilir."
                        }
                    ],
                    "cezalar": ["Serbest atışlar + ön sahada masa karşısı topu oyuna sokma hakkı."],
                    "prosedurler": [],
                    "etiketler": ["oyunun akışını bozan faul", "disruptive foul", "DI", "hızlı hücum", "açık yol", "süre durdurma taktiği"]
                },
                {
                    "madde_no": 38,
                    "madde_adi": "Kasti faul",
                    "ingilizce_madde_adi": "Flagrant foul",
                    "2024_karsiligi_madde_no": "YENİ (2024 Madde 37 Sportmenlik Dışı Faulün sert/şiddetli boyutu)",
                    "2026_degisiklik_durumu": "2026 YENİ KURAL (Flagrant Foul - Ağır, sert, basketbol dışı ve yaralayıcı temaslar buraya alındı; 2 kasti faul veya 1 kasti + 1 teknik Kategori 1 = GD!).",
                    "fikralar": [
                        {
                            "fikra_no": "38.1.1",
                            "baslik": "Tanım ve kriterler",
                            "metin": "Kasti faul, bir oyuncunun rakibiyle kurduğu sportmenlik ruhu ve adil oyun anlayışı ilkelerine aykırı olan ve niteliği ve/veya şiddet derecesi bakımından kişisel faul veya oyun akışını bozan faul sınırlarını aşan kurallara aykırı bir temastır. Kriterler şunlardır: 1) Toplu ya da topsuz rakibine karşı basketbol oyunu içerisinde olmayan harekette bulunmak. 2) Rakibinin yaralanmasına neden olan veya neden olabilecek sakınmasız, şiddet içeren ya da tehlikeli bir hareket. 3) Topa veya rakibine müdahale etmek amacıyla yapılan aşırı ve sert temas. Hakem kasti faulleri oyun boyunca tutarlı yorumlamalı ve sadece hareketi değerlendirmelidir."
                        },
                        {
                            "fikra_no": "38.2.1",
                            "baslik": "Faulün kaydı",
                            "metin": "Kasti faul, faulü yapan oyuncunun kendisine yazılır ('FL') ve takım faullerinden biri olarak sayılır."
                        },
                        {
                            "fikra_no": "38.2.2",
                            "baslik": "Cezası",
                            "metin": "Faul yapılan oyuncuya serbest atış(lar) verilecek ve sonrasında takımın ön sahasındaki hakem masası karşısındaki topu oyuna sokma çizgisinden top oyuna sokulacaktır (Birinci çeyrek başlamadan önce verilmişse orta dairede hava atışı yapılır). Serbest atış sayısı: Atış halinde olmayan oyuncuya: 2 serbest atış; Atış halindeki oyuncuya başarılı atışta: Sayı geçerli + 1 serbest atış; Atış halindeki oyuncuya başarısız atışta: 2 veya 3 serbest atış verilir."
                        },
                        {
                            "fikra_no": "38.2.3",
                            "baslik": "Oyundan diskalifiye (GD) şartları",
                            "metin": "Bir oyuncu: 2 kasti faul ('FL'); veya 2 Kategori 1 teknik faul ('T'); veya 1 Kategori 1 teknik faul ve 1 kasti faul aldığında maçın geri kalanından diskalifiye edilir (GD)."
                        },
                        {
                            "fikra_no": "38.2.4",
                            "baslik": "Ek ceza uygulanmaması",
                            "metin": "Bir oyuncu Madde 38.2.3'e göre diskalifiye edilirse, sadece bu kasti faul cezalandırılır ve diskalifiyeden dolayı ek bir ceza uygulanmaz."
                        }
                    ],
                    "cezalar": ["Serbest atışlar + ön sahada masa karşısı topu oyuna sokma hakkı; birikimde GD."],
                    "prosedurler": [],
                    "etiketler": ["kasti faul", "flagrant foul", "FL", "sert temas", "şiddet", "diskalifiye", "GD"]
                },
                {
                    "madde_no": 39,
                    "madde_adi": "Diskalifiye edici faul",
                    "ingilizce_madde_adi": "Disqualifying foul",
                    "2024_karsiligi_madde_no": 38,
                    "2026_degisiklik_durumu": "Madde numarası 38'den 39'a kaydırıldı ve yeni faul yapısıyla senkronize edildi.",
                    "fikralar": [
                        {
                            "fikra_no": "39.1.1",
                            "baslik": "Tanım",
                            "metin": "Diskalifiye edici faul, bir oyuncunun, yedeğin, oyun dışı kalmış oyuncunun, başantrenörün, yardımcı antrenörün veya takım kafilesi üyesinin açıkça sportmenlik dışı ve/veya şiddet içeren herhangi bir kural dışı eylemidir."
                        },
                        {
                            "fikra_no": "39.1.2",
                            "baslik": "Salonu terk etme zorunluluğu",
                            "metin": "Diskalifiye edilen kişi derhal soyunma odasına gitmeli ve maç boyunca orada kalmalı ya da salon binasını terk etmelidir."
                        },
                        {
                            "fikra_no": "39.2.1",
                            "baslik": "Cezası",
                            "metin": "Diskalifiye edici faul yapan kişiye 'D' veya takım sırasındakiler için 'B'/'BD' olarak kaydedilir. Rakip takıma 2 serbest atış verilir ve ardından takımın ön sahasındaki masa karşısındaki topu oyuna sokma çizgisinden top oyuna sokulur."
                        }
                    ],
                    "cezalar": ["2 serbest atış + ön saha oyuna sokma hakkı + salondan ihraç."],
                    "prosedurler": [],
                    "etiketler": ["diskalifiye edici faul", "D", "ihraç", "soyunma odası", "şiddet"]
                },
                {
                    "madde_no": 40,
                    "madde_adi": "Kavga",
                    "ingilizce_madde_adi": "Fighting",
                    "2024_karsiligi_madde_no": 39,
                    "2026_degisiklik_durumu": "Madde numarası 39'dan 40'a kaydırıldı.",
                    "fikralar": [
                        {
                            "fikra_no": "40.1",
                            "baslik": "Tanım",
                            "metin": "Kavga, iki veya daha fazla rakip (oyuncular veya takım sırası mensupları) arasındaki fiziksel çatışmadır."
                        },
                        {
                            "fikra_no": "40.2",
                            "baslik": "Kural",
                            "metin": "Kavga sırasında veya kavgaya yol açabilecek herhangi bir durumda takım sırası bölgesini terk eden tüm yedekler, oyun dışı kalmış oyuncular ve takım kafilesi üyeleri diskalifiye edilir. Sadece başantrenör ve birinci yardımcı antrenör hakemlere yardımcı olmak amacıyla sırayı terk edebilir."
                        },
                        {
                            "fikra_no": "40.3",
                            "baslik": "Cezası",
                            "metin": "Sırayı terk eden her kişi için başantrenöre tek bir teknik faul ('B') yazılır ve rakibe 2 serbest atış ve ön sahada topu oyuna sokma hakkı verilir."
                        }
                    ],
                    "cezalar": ["Başantrenöre teknik faul + serbest atışlar."],
                    "prosedurler": [],
                    "etiketler": ["kavga", "fighting", "takım sırasını terk etme", "diskalifiye"]
                }
            ]
        },

        # =========================================================================
        # KURAL YEDİ – GENEL ESASLAR (RULE SEVEN – GENERAL PROVISIONS)
        # =========================================================================
        {
            "kural_no": 7,
            "kural_adi": "Genel Esaslar",
            "ingilizce_kural_adi": "General Provisions",
            "maddeler": [
                {
                    "madde_no": 41,
                    "madde_adi": "Oyuncu/Başantrenör faul limitleri ve oyundan diskalifiyeler",
                    "ingilizce_madde_adi": "Foul limits by a player/head coach and game disqualifications",
                    "2024_karsiligi_madde_no": 40,
                    "2026_degisiklik_durumu": "Madde numarası 40'tan 41'e kaydırıldı; yeni Kategori 1 teknik faul, kasti faul ve başantrenör limitleri ile güncellendi.",
                    "fikralar": [
                        {
                            "fikra_no": "41.1",
                            "baslik": "Oyuncunun 5 faul alması",
                            "metin": "Bir maçta 5 faul (kişisel, teknik Kategori 1 veya 2, oyunun akışını bozan veya kasti) alan bir oyuncu hakem tarafından bilgilendirilir ve derhal oyundan çıkmalıdır. 30 saniye içinde değiştirilmelidir."
                        },
                        {
                            "fikra_no": "41.2",
                            "baslik": "Oyuncunun oyundan diskalifiyesi (GD)",
                            "metin": "Bir oyuncu 2 adet kasti faul, 2 adet Kategori 1 teknik faul veya 1 adet Kategori 1 teknik faul ve 1 adet kasti faul aldığında maçın geri kalanından diskalifiye edilir."
                        },
                        {
                            "fikra_no": "41.3",
                            "baslik": "Başantrenörün diskalifiyesi",
                            "metin": "Başantrenör 2 adet 'C' veya 3 adet 'B'/'BD'/'C' teknik faul aldığında maçın geri kalanından diskalifiye edilir."
                        }
                    ],
                    "cezalar": ["Oyuncunun/başantrenörün oyundan çıkarılması."],
                    "prosedurler": [],
                    "etiketler": ["faul limitleri", "5 faul", "oyundan diskalifiye", "GD", "30 saniye"]
                },
                {
                    "madde_no": 42,
                    "madde_adi": "Takım faulleri: Cezası",
                    "ingilizce_madde_adi": "Team fouls: Penalty",
                    "2024_karsiligi_madde_no": 41,
                    "2026_degisiklik_durumu": "Madde numarası 41'den 42'ye kaydırıldı.",
                    "fikralar": [
                        {
                            "fikra_no": "42.1",
                            "baslik": "Tanım",
                            "metin": "Bir çeyrekte bir takımın oyuncuları tarafından yapılan kişisel, teknik, oyunun akışını bozan veya kasti fauller takım faulü olarak sayılır."
                        },
                        {
                            "fikra_no": "42.2",
                            "baslik": "Kural",
                            "metin": "Bir takım bir çeyrekte 4 takım faulü yaptığında takım faulü cezası durumuna girer. Uzatma periyotlarında yapılan tüm takım faulleri dördüncü çeyreğin devamı sayılır."
                        },
                        {
                            "fikra_no": "42.3",
                            "baslik": "Cezası",
                            "metin": "Bir takım takım faulü cezası durumundayken, atış halinde olmayan bir oyuncuya yapılan sonraki tüm oyuncu kişisel faulleri, topu oyuna sokma yerine 2 serbest atış ile cezalandırılır (topun kontrolü hücum takımındaysa hücum faulleri hariçtir)."
                        }
                    ],
                    "cezalar": ["Her faul için 2 serbest atış verilir."],
                    "prosedurler": [],
                    "etiketler": ["takım faulleri", "4 faul limiti", "takım faul cezası", "2 serbest atış"]
                },
                {
                    "madde_no": 43,
                    "madde_adi": "Özel durumlar",
                    "ingilizce_madde_adi": "Special situations",
                    "2024_karsiligi_madde_no": 42,
                    "2026_degisiklik_durumu": "Madde numarası 42'den 43'e kaydırıldı.",
                    "fikralar": [
                        {
                            "fikra_no": "43.1",
                            "baslik": "Tanım",
                            "metin": "Aynı durdurulmuş saat aralığında birden fazla faul ve/veya ihlal kararı verildiğinde özel durumlar ortaya çıkar."
                        },
                        {
                            "fikra_no": "43.2",
                            "baslik": "Prosedür ve cezaların iptali",
                            "metin": "Tüm fauller kaydedilir ve cezaları belirlenir. Her iki takıma verilen eşit cezalar (serbest atışlar ve topa sahip olma hakları) veriliş sırasına göre birbirini iptal eder. İptal edilmeyen kalan cezalar veriliş sırasına göre uygulanır."
                        }
                    ],
                    "cezalar": ["Eşit cezalar birbirini iptal eder."],
                    "prosedurler": [],
                    "etiketler": ["özel durumlar", "ceza iptali", "zincirleme fauller"]
                },
                {
                    "madde_no": 44,
                    "madde_adi": "Serbest atışlar",
                    "ingilizce_madde_adi": "Free throws",
                    "2024_karsiligi_madde_no": 43,
                    "2026_degisiklik_durumu": "Madde numarası 43'ten 44'e kaydırıldı.",
                    "fikralar": [
                        {
                            "fikra_no": "44.1",
                            "baslik": "Tanım",
                            "metin": "Serbest atış, bir oyuncuya serbest atış çizgisinin gerisinden ve yarım dairenin içinden engellenmeksizin 1 sayı kazanması için verilen fırsattır."
                        },
                        {
                            "fikra_no": "44.2",
                            "baslik": "Kural ve ribaund dizilimi",
                            "metin": "Serbest atışı faul yapılan oyuncu kullanmalıdır. Serbest atış ribaund yerlerinde savunma takımından en fazla 3 oyuncu, hücum takımından en fazla 2 oyuncu yer alabilir. Serbest atışı atan oyuncu hakemin topu kullanımına vermesinden itibaren 5 saniye içinde atışını yapmalı ve top çembere temas edene kadar serbest atış çizgisine basmamalıdır."
                        },
                        {
                            "fikra_no": "44.3",
                            "baslik": "İhlaller",
                            "metin": "Ribaunddaki oyuncular top atıcının elini terk edene kadar ribaund alanlarına giremezler. 3 sayı bölgesindeki oyuncular top çembere değene kadar içeri giremezler."
                        }
                    ],
                    "cezalar": ["Atıcı ihlal yaparsa sayı sayılmaz; savunma yaparsa başarılıysa sayı geçerli, başarısızsa tekrar."],
                    "prosedurler": [],
                    "etiketler": ["serbest atışlar", "5 saniye", "ribaund dizilimi", "çizgi ihlali"]
                },
                {
                    "madde_no": 45,
                    "madde_adi": "Düzeltilebilir hatalar",
                    "ingilizce_madde_adi": "Correctable errors",
                    "2024_karsiligi_madde_no": 44,
                    "2026_degisiklik_durumu": "Madde numarası 44'ten 45'e kaydırıldı; Kategori 1 ve Kategori 2 hata ayrımı ve IRS bağlantısı detaylandırıldı.",
                    "fikralar": [
                        {
                            "fikra_no": "45.1",
                            "baslik": "Tanım ve hata kategorileri",
                            "metin": "Hakemler yalnızca kurallarda belirtilen şu durumlar meydana geldiğinde bir hatayı düzeltebilirler: Kategori 1 Hatalar: Hak edilmeyen bir veya daha fazla serbest atış verilmesi; Hak edilen serbest atış(lar)ın verilmemesi; Yanlış oyuncuya serbest atış kullandırılması; Yanlış sepete serbest atış kullandırılması. Kategori 2 Hatalar: Hakemlerin yanlışlıkla bir sayı geçerli sayması veya iptal etmesi."
                        },
                        {
                            "fikra_no": "45.2",
                            "baslik": "Zaman sınırları",
                            "metin": "Hatanın düzeltilebilir olması için, hatanın ardından oyun saatinin ilk kez çalışmasından sonra, topun canlı hale gelmesinin ardından saatin ilk kez durduğu andan önce hakemler veya masa görevlileri tarafından tespit edilmesi gerekir."
                        },
                        {
                            "fikra_no": "45.3",
                            "baslik": "Düzeltme prosedürü",
                            "metin": "Hata tespit edildiğinde oyun derhal durdurulur. Hata sırasında veya hatadan sonra işlenen kişisel fauller, teknik fauller ve geçen süre iptal edilmez."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": ["Hatanın düzeltilmesi ve oyunun kaldığı yerden devam ettirilmesi."],
                    "etiketler": ["düzeltilebilir hatalar", "kategori 1", "kategori 2", "yanlış serbest atış", "zaman sınırı"]
                }
            ]
        },

        # =========================================================================
        # KURAL SEKİZ – HAKEMLER, MASA GÖREVLİLERİ, KOMİSER: GÖREVLERİ VE YETKİLERİ
        # (RULE EIGHT – REFEREES, TABLE OFFICIALS, COMMISSIONER: DUTIES AND POWERS)
        # =========================================================================
        {
            "kural_no": 8,
            "kural_adi": "Hakemler, Masa Görevlileri, Komiser: Görevleri ve Yetkileri",
            "ingilizce_kural_adi": "Referees, Table Officials, Commissioner: Duties and Powers",
            "maddeler": [
                {
                    "madde_no": 46,
                    "madde_adi": "Hakemler, masa görevlileri ve komiser",
                    "ingilizce_madde_adi": "Referees, table officials and commissioner",
                    "2024_karsiligi_madde_no": 45,
                    "2026_degisiklik_durumu": "Madde numarası 45'ten 46'ya kaydırıldı.",
                    "fikralar": [
                        {
                            "fikra_no": "46.1",
                            "baslik": "Hakem heyeti",
                            "metin": "Hakemler 1 başhakem ve 1 veya 2 yardımcı hakemden oluşur. Kendilerine masa görevlileri ve varsa bir teknik delege/komiser yardımcı olur."
                        },
                        {
                            "fikra_no": "46.2",
                            "baslik": "Masa görevlileri",
                            "metin": "Masa görevlileri: Sayı görevlisi, yardımcı sayı görevlisi, saat görevlisi ve şut saati görevlisidir."
                        },
                        {
                            "fikra_no": "46.3",
                            "baslik": "Tarafsızlık",
                            "metin": "Hakemler, masa görevlileri ve teknik delege/komiser oyunu kurallara uygun olarak tarafsızlıkla yönetmelidir."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["hakemler", "başhakem", "masa görevlileri", "komiser", "tarafsızlık"]
                },
                {
                    "madde_no": 47,
                    "madde_adi": "Başhakem: Görevleri ve yetkileri",
                    "ingilizce_madde_adi": "Crew chief: Duties and powers",
                    "2024_karsiligi_madde_no": 46,
                    "2026_degisiklik_durumu": "Madde numarası 46'dan 47'ye kaydırıldı.",
                    "fikralar": [
                        {
                            "fikra_no": "47.1",
                            "baslik": "Donanım kontrolü",
                            "metin": "Başhakem maçta kullanılacak tüm donanımları inceler ve onaylar."
                        },
                        {
                            "fikra_no": "47.2",
                            "baslik": "Resmi saatleri ve masa görevlilerini belirleme",
                            "metin": "Resmi oyun saatini, şut saatini, kronometreyi ve masa görevlilerini belirler."
                        },
                        {
                            "fikra_no": "47.3",
                            "baslik": "Maç topunu seçme",
                            "metin": "Ev sahibi takımın sağladığı en az 2 kullanılmış top arasından maç topunu seçer."
                        },
                        {
                            "fikra_no": "47.4",
                            "baslik": "Tehlikeli nesnelere izin vermeme",
                            "metin": "Diğer oyuncular için yaralanmaya neden olabilecek nesneleri hiçbir oyuncunun takmasına izin vermez."
                        },
                        {
                            "fikra_no": "47.5",
                            "baslik": "Hava atışı ve periyot başlatma",
                            "metin": "Birinci çeyreğin başında hava atışını yönetir ve diğer tüm çeyrekleri sırayla topa sahip olma ile başlatır."
                        },
                        {
                            "fikra_no": "47.6",
                            "baslik": "Oyunu durdurma yetkisi",
                            "metin": "Koşullar gerektirdiğinde oyunu durdurma yetkisine sahiptir."
                        },
                        {
                            "fikra_no": "47.7",
                            "baslik": "Hükmen yenilgi kararı",
                            "metin": "Bir takımın maçı hükmen kaybettiğine karar verme yetkisine sahiptir."
                        },
                        {
                            "fikra_no": "47.8",
                            "baslik": "Maç kağıdını inceleme",
                            "metin": "Oyun süresinin sonunda veya gerekli olan herhangi bir zamanda maç kağıdını dikkatlice inceler."
                        },
                        {
                            "fikra_no": "47.9",
                            "baslik": "Maç kağıdını imzalama ve yetkinin bitişi",
                            "metin": "Oyun süresinin sonunda maç kağıdını onaylar ve imzalar; bu işlem hakemlerin maçla olan idari bağını ve yetkisini sonlandırır. Hakemlerin yetkisi planlanan maç saatinden 20 dakika önce sahaya çıktıklarında başlar."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["başhakem", "yetkiler", "donanım onayı", "maç kağıdı imzalama"]
                },
                {
                    "madde_no": 48,
                    "madde_adi": "Hakemler: Görevleri ve yetkileri",
                    "ingilizce_madde_adi": "Referees: Duties and powers",
                    "2024_karsiligi_madde_no": 47,
                    "2026_degisiklik_durumu": "Madde numarası 47'den 48'e kaydırıldı.",
                    "fikralar": [
                        {
                            "fikra_no": "48.1",
                            "baslik": "Karar yetkisi",
                            "metin": "Hakemler, sınır çizgileri içinde veya dışında, sayı masası ve takım sıraları yakınında işlenen tüm kural ihlallerine ilişkin karar verme yetkisine sahiptir."
                        },
                        {
                            "fikra_no": "48.2",
                            "baslik": "Düdük çalma",
                            "metin": "Hakemler bir kural ihlali olduğunda, çeyrek/uzatma sona erdiğinde veya oyunu durdurmak gerektiğinde düdük çalarlar."
                        },
                        {
                            "fikra_no": "48.3",
                            "baslik": "Temel ilkeler ve Avantaj/Dezavantaj",
                            "metin": "Hakemler karar verirken şu temel ilkeleri gözetirler: Kuralların ruhu ve bütünlüğü; Avantaj/Dezavantaj kavramının tutarlı uygulanması (oyunun akışını gereksiz kesmeme); Sağduyu ve hissetme; Oyun kontrolü ile oyun akışı arasındaki denge."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["hakemler", "düdük", "avantaj dezavantaj", "sağduyu", "oyun kontrolü"]
                },
                {
                    "madde_no": 49,
                    "madde_adi": "Sayı görevlisi ve yardımcı sayı görevlisi: Görevleri",
                    "ingilizce_madde_adi": "Scorer and assistant scorer: Duties",
                    "2024_karsiligi_madde_no": 48,
                    "2026_degisiklik_durumu": "Madde numarası 48'den 49'a kaydırıldı; yeni DI, FL, T (Kat 1 ve 2) ve diskalifiye işaretleme takipleri eklendi.",
                    "fikralar": [
                        {
                            "fikra_no": "49.1",
                            "baslik": "Sayı görevlisinin görevleri",
                            "metin": "Sayı görevlisine bir maç kağıdı verilir ve şunların kaydını tutar: Takımlar ve oyuncu listeleri, ilk 5 oyuncular ve yedekler; Yapılan sayılar (sahadan atışlar ve serbest atışlar kronolojisi); Her oyuncuya ve başantrenöre verilen fauller (2 kasti faul, 2 Kategori 1 teknik faul veya 1 kasti + 1 Kategori 1 teknik faul alan oyuncunun derhal hakeme bildirilmesi); Molalar ve kalan mola hakları; Sırayla topa sahip olma okunun yönetimi; Takımların kullandığı başantrenör itiraz hakkı (HCC)."
                        },
                        {
                            "fikra_no": "49.2",
                            "baslik": "Yardımcı sayı görevlisinin görevleri",
                            "metin": "Yardımcı sayı görevlisi sayı panosunu (skorboard) çalıştırır ve sayı görevlisine ve saat görevlisine yardımcı olur. Skorboard ile maç kağıdı arasında uyuşmazlık olduğunda maç kağıdı esas alınır."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["sayı görevlisi", "yardımcı sayı görevlisi", "maç kağıdı", "skorboard", "faul kaydı", "hcc kaydı"]
                },
                {
                    "madde_no": 50,
                    "madde_adi": "Saat görevlisi: Görevleri",
                    "ingilizce_madde_adi": "Timer: Duties",
                    "2024_karsiligi_madde_no": 49,
                    "2026_degisiklik_durumu": "Madde numarası 49'dan 50'ye kaydırıldı; GD işaretleyicisi görevi eklendi.",
                    "fikralar": [
                        {
                            "fikra_no": "50.1",
                            "baslik": "Saat görevlisinin genel görevleri",
                            "metin": "Saat görevlisine bir oyun saati ve bir kronometre verilir ve şunları yapar: Oyun süresini, molaları ve oyun aralarını ölçer; Çeyrek veya uzatma periyodu sonunda oyun saati sinyalinin çok yüksek sesle ve otomatik olarak çalmasını sağlar; Bir oyuncunun faul sayısını oyuncu faul göstergeleri ile her iki başantrenöre gösterir; Bir oyuncu veya antrenör oyundan diskalifiye edildiğinde GD göstergesini kaldırır; Bir oyuncu 5 faul aldığında derhal hakeme bildirir; Takım faul göstergelerini yönetir (4. takım faulünden sonra kırmızı göstergeyi açar); Molaları ve oyuncu değişikliklerini uygular."
                        },
                        {
                            "fikra_no": "50.2",
                            "baslik": "Oyun saatinin başlatılması",
                            "metin": "Oyun saatini: Hava atışında top bir sıçrayan tarafından nizami olarak çelindiğinde; Başarısız son serbest atıştan sonra canlı top sahada herhangi bir oyuncuya dokunduğunda; Topu oyuna sokmada top sahada herhangi bir oyuncuya nizami olarak dokunduğunda başlatır."
                        },
                        {
                            "fikra_no": "50.3",
                            "baslik": "Oyun saatinin durdurulması",
                            "metin": "Oyun saatini: Çeyrek ve uzatma periyotlarının sonunda süre bittiğinde; Top canlıyken hakem düdük çaldığında; Mola talep etmiş bir takıma karşı sayı atıldığında; Dördüncü çeyreğin ve her uzatmanın son 2:00 dakikasında başarılı bir sahadan sayı olduğunda durdurur."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["saat görevlisi", "oyun saati", "kronometre", "saatin başlatılması", "saatin durdurulması", "gd göstergesi"]
                },
                {
                    "madde_no": 51,
                    "madde_adi": "Şut saati görevlisi: Görevleri",
                    "ingilizce_madde_adi": "Shot clock operator: Duties",
                    "2024_karsiligi_madde_no": 50,
                    "2026_degisiklik_durumu": "Madde numarası 50'den 51'e kaydırıldı.",
                    "fikralar": [
                        {
                            "fikra_no": "51.1",
                            "baslik": "Şut saatinin başlatılması veya yeniden başlatılması",
                            "metin": "Şut saatini: Sahada bir takım canlı bir topun kontrolünü kazandığında; Topu oyuna sokmada top sahada herhangi bir oyuncuya nizami olarak dokunduğunda başlatır."
                        },
                        {
                            "fikra_no": "51.2",
                            "baslik": "Şut saatinin durdurulması (resetlenmeden)",
                            "metin": "Topun saha dışına çıkması, sakatlanma, çift faul, teknik faul veya eşit ceza iptalleri nedeniyle daha önce topa sahip olan takıma top oyuna sokma hakkı verildiğinde şut saati durdurulur ancak resetlenmez. Ön sahada 14 saniye veya daha fazla süre varken yapılan faul/ihlallerde süre kaldığı yerden devam eder."
                        },
                        {
                            "fikra_no": "51.3",
                            "baslik": "Şut saatinin 24 saniyeye resetlenmesi",
                            "metin": "Top nizami olarak sepete girdiğinde; Top rakip sepetin çemberine çarptıktan sonra daha önce top kontrolüne sahip olmayan takım tarafından kontrol edildiğinde; Takıma geri sahadan topu oyuna sokma hakkı verildiğinde şut saati durdurulur ve 24 saniyeye resetlenir."
                        },
                        {
                            "fikra_no": "51.4",
                            "baslik": "Şut saatinin 14 saniyeye resetlenmesi",
                            "metin": "Top rakip çembere temas ettikten sonra hücum takımı ribaundı aldığında; Hücum takımına ön sahada faul veya kural ihlali sonucu topu oyuna sokma hakkı verildiğinde ve şut saatinde 13 saniye veya daha az kalmışsa şut saati 14 saniyeye ayarlanır."
                        }
                    ],
                    "cezalar": [],
                    "prosedurler": [],
                    "etiketler": ["şut saati görevlisi", "24 saniye", "14 saniye", "resetleme kuralları"]
                }
            ]
        }
    ]

    appendices = [
        # =========================================================================
        # EK A – HAKEM İŞARETLERİ (APPENDIX A – REFEREES' SIGNALS)
        # =========================================================================
        {
            "ek_kodu": "EK A",
            "ek_adi": "Hakem İşaretleri",
            "ingilizce_ek_adi": "Referees' Signals",
            "2026_degisiklik_durumu": "Güncellendi (Oyunun geciktirilmesi işareti, Oyunun akışını bozan faul işareti ve Kasti faul işareti eklendi).",
            "bolumler": [
                {
                    "bolum_kodu": "A.1",
                    "baslik": "Oyun Saati Sinyalleri",
                    "metin": "1) Saati Durdurma: Açık avuçla bir kol yukarı kaldırılır. 2) Faul İçin Saati Durdurma: Yumruk sıkılı olarak bir kol yukarı kaldırılır, diğer el avuç içi açık şekilde faul yapan oyuncuyu işaret eder. 3) Saati Başlatma: Kol yukarıdan aşağıya doğru doğrama hareketiyle indirilir."
                },
                {
                    "bolum_kodu": "A.2",
                    "baslik": "Sayı İşaretleri",
                    "metin": "1) 1 Sayı: Bir parmak yukarı kaldırılır, bilek bükülür. 2) 2 Sayı: İki parmak yukarı kaldırılır, bilek bükülür. 3) 3 Sayı Denemesi: Üç parmak açık kol yukarı uzatılır. 4) Başarılı 3 Sayı: Her iki kol üçer parmak açık yukarı kaldırılır."
                },
                {
                    "bolum_kodu": "A.3",
                    "baslik": "İdari İşaretler ve Yeni Uyarı İşaretleri",
                    "metin": "1) Değişiklik: Ön kollar göğüs hizasında çaprazlanır (X). 2) İzin Verme: Açık avuç içi vücuda doğru çağırır. 3) Mola: Bir elin işaret parmağı diğer elin açık avucuna dik dokundurularak 'T' yapılır. 4) İletişim: Başparmak yukarı. 5) Görünür Sayma: Kol dirsekten bükülü avuç açık saniyeleri sayar. 6) Oyunun Geciktirilmesi Uyarısı (YENİ 2026): İki parmakla bileğe dokunma / işaret etme hareketi."
                },
                {
                    "bolum_kodu": "A.4",
                    "baslik": "İhlal İşaretleri",
                    "metin": "1) Hatalı Yürüme (Travelling): Yumruklar birbirinin etrafında döndürülür. 2) Kural Dışı Dripling / Çift Dripling: Her iki el avuç içleri aşağı bakacak şekilde alternatif aşağı yukarı hareket ettirilir. 3) Top Taşıma: Avuç içi yarı döndürülerek gösterilir. 4) 3 Saniye: Üç parmak yatay uzatılır. 5) 5 Saniye: Beş parmak açık kol uzatılır. 6) 8 Saniye: Sekiz parmak gösterilir. 7) 24 Saniye: Parmak uçları omuza dokundurulur. 8) Geri Sahaya Dönen Top: Kol vücudun önünde sağa sola sallanır. 9) Kasten Tekme Atma: Ayak işaret edilir."
                },
                {
                    "bolum_kodu": "A.5",
                    "baslik": "Faul Türü İşaretleri (Yeni Faul Kategorileri Dahil)",
                    "metin": "1) Tutma: Bilek kavranır. 2) Bloklama: Her iki el kalçalara konur. 3) İtme / Topsuz Şarj: İki el öne doğru itme hareketi yapar. 4) El Kontrolü (Handchecking): Bir bilek diğer elle öne doğru tutulur. 5) Topla Şarj: Yumruk diğer açık avuca vurulur. 6) Kural Dışı Kol / Dirsek Teması: Dirsek geriye doğru savrulur. 7) Başa Temas: Başın yanına dokunulur. 8) Teknik Faul: İki elle 'T' şekli oluşturulur. 9) Oyunun Akışını Bozan Faul (YENİ 2026): Kollar göğüs hizasında öne doğru çapraz tutulup iki el açık şekilde kesme/ayırma hareketi yapılır. 10) Kasti Faul (YENİ 2026): Başın üzerinde yumruk yapılmış iki kol çaprazlanır. 11) Diskalifiye Edici Faul: İki el sıkılı yumruk havaya kaldırılır."
                }
            ]
        },

        # =========================================================================
        # EK B – MAÇ KAĞIDI (APPENDIX B – THE SCORESHEET)
        # =========================================================================
        {
            "ek_kodu": "EK B",
            "ek_adi": "Maç Kağıdı",
            "ingilizce_ek_adi": "The Scoresheet",
            "2026_degisiklik_durumu": "Önemli Değişiklik (Yeni faul kısaltmaları: DI = Oyunun akışını bozan faul, FL = Kasti faul, T = Teknik faul Kat 1 ve Kat 2, C = Başantrenör Kat 1, B = Sıra Kat 1, BD = Sıra Diskalifiye; Diskalifiyeye yol açan faullerin yuvarlak içine alınması ilkesi getirildi).",
            "bolumler": [
                {
                    "bolum_kodu": "B.1",
                    "baslik": "Maç Kağıdının Yapısı ve Onayı",
                    "metin": "Maç kağıdı, FIBA onaylı standart formdur. Sayı görevlisi tarafından mavi/siyah ve kırmızı kalemlerle kurallara uygun olarak doldurulur."
                },
                {
                    "bolum_kodu": "B.2",
                    "baslik": "2026 Yeni Faul İşaretleme Kodları",
                    "metin": "1) 'P': Kişisel faul (serbest atış varsa yanına 1, 2 veya 3 yazılır: P1, P2, P3). 2) 'DI': Oyunun akışını bozan faul (Disruptive foul - serbest atış sayısı eklenir: DI2, DI3). 3) 'FL': Kasti faul (Flagrant foul - serbest atış sayısı eklenir: FL2, FL3). 4) 'T': Oyuncuya verilen Kategori 1 veya Kategori 2 teknik faul (T1). 5) 'C': Başantrenörün kişisel sportmenlik dışı davranışı için verilen Kategori 1 teknik faul (C1). 6) 'B': Takım sırasındaki kişilerin sportmenlik dışı davranışı için başantrenöre verilen Kategori 1 teknik faul (B1). 7) 'BD': Takım sırasındaki bir kişinin oyundan ihraç edilmesine neden olan diskalifiye edici faulün başantrenöre kaydı (BD2). 8) 'D': Diskalifiye edici faul (D2)."
                },
                {
                    "bolum_kodu": "B.3",
                    "baslik": "Oyundan Diskalifiye (GD) Yuvarlak Kuralı",
                    "metin": "Bir oyuncunun veya başantrenörün oyundan diskalifiye edilmesine yol açan son faul işareti ('FL', 'T', 'C', 'B' veya 'BD'), netlik sağlamak amacıyla bir daire (yuvarlak) içine alınır."
                },
                {
                    "bolum_kodu": "B.4",
                    "baslik": "Kronolojik Sayı ve Özet",
                    "metin": "Sayı görevlisi atılan her sayıyı kronolojik sütunda ilgili takımın toplam skorunun üzerini çizerek ve sayıyı atan oyuncunun numarasını yanına yazarak kaydeder."
                }
            ]
        },

        # =========================================================================
        # EK C – İTİRAZ PROSEDÜRÜ (APPENDIX C – PROTEST PROCEDURE)
        # =========================================================================
        {
            "ek_kodu": "EK C",
            "ek_adi": "İtiraz Prosedürü",
            "ingilizce_ek_adi": "Protest Procedure",
            "2026_degisiklik_durumu": "Mevcut kural korundu.",
            "bolumler": [
                {
                    "bolum_kodu": "C.1",
                    "baslik": "İtiraz Hakkı",
                    "metin": "Bir takım, hakemlerin veya masa görevlilerinin kurallara aykırı bir kararı sonucu maçın sonucunun etkilendiğini düşünüyorsa itiraz edebilir."
                },
                {
                    "bolum_kodu": "C.2",
                    "baslik": "Prosedür",
                    "metin": "1) Takım kaptanı maçın bitiminden hemen sonra başhakeme itiraz niyetini bildirir ve maç kağıdını imzalar. 2) Başantrenör veya kulüp yetkilisi maçın bitiminden sonra en geç 1 saat içinde itirazın yazılı gerekçesini başhakeme veya organizasyon temsilcisine sunar. 3) Belirlenen itiraz harcı resmi hesaba yatırılır."
                }
            ]
        },

        # =========================================================================
        # EK D – TAKIMLARIN SIRALAMASI (APPENDIX D – CLASSIFICATION OF TEAMS)
        # =========================================================================
        {
            "ek_kodu": "EK D",
            "ek_adi": "Takımların Sıralaması",
            "ingilizce_ek_adi": "Classification of Teams",
            "2026_degisiklik_durumu": "Önemli Değişiklik (D.5.2 maddesi eklenerek turnuva eleme turlarında elenen 5-8, 9-12 ve 13-16 sıralama kriterleri netleştirildi).",
            "bolumler": [
                {
                    "bolum_kodu": "D.1",
                    "baslik": "Puanlama Sistemi",
                    "metin": "Lig usulü turnuvalarda: Galibiyete 2 puan; Mağlubiyete (kendiliğinden yenilgi dahil) 1 puan; Hükmen mağlubiyete 0 puan verilir."
                },
                {
                    "bolum_kodu": "D.2",
                    "baslik": "İki veya Daha Fazla Takımın Puan Eşitliği",
                    "metin": "İki veya daha fazla takım aynı puana sahipse, bu takımların kendi aralarında oynadıkları maçlar dikkate alınır: 1) Kendi aralarındaki maçlarda daha fazla galibiyet alan; 2) Kendi aralarındaki maçlarda daha yüksek sayı farkı (averaj); 3) Kendi aralarındaki maçlarda daha fazla atılan sayı; 4) Gruptaki tüm maçlardaki toplam sayı farkı; 5) Gruptaki tüm maçlarda atılan toplam sayı. Eşitlik bozulmazsa FIBA Sıralaması veya kura uygulanır."
                },
                {
                    "bolum_kodu": "D.5.2",
                    "baslik": "Turnuva Eleme Turlarında Elenen Takımların Sıralaması (YENİ 2026)",
                    "metin": "Grup Aşaması'ndan sonra elenen takımları (13.-16.) ve Çeyrek Final Eleme Turu'nda (9.-12.) veya Çeyrek Final'de (5.-8.) elenen takımları sıralamak amacıyla her eleme aşamasında elenen 4 takım tek bir sanal gruba yerleştirilir. Şu kriterler sırayla uygulanır: 1) Grup Aşaması'nda oynanan tüm maçların ardından daha yüksek grup sıralaması; 2) Grup Aşaması'nda oynanan tüm maçlarda daha iyi galibiyet-mağlubiyet sayısı; 3) Grup Aşaması'nda oynanan tüm maçlardaki toplam sayı farkı (toplam averaj); 4) Grup Aşaması'nda oynanan tüm maçlarda daha fazla atılan sayı. Karar verilemiyorsa ilgili FIBA sıralaması esas alınır."
                }
            ]
        },

        # =========================================================================
        # EK E – MEDYA MOLALARI (APPENDIX E – MEDIA TIME-OUTS)
        # =========================================================================
        {
            "ek_kodu": "EK E",
            "ek_adi": "Medya Molaları",
            "ingilizce_ek_adi": "Media Time-outs",
            "2026_degisiklik_durumu": "Mevcut kural korundu.",
            "bolumler": [
                {
                    "bolum_kodu": "E.1",
                    "baslik": "Tanım ve Kural",
                    "metin": "Yayıncı kuruluşların bulunduğu müsabakalarda her çeyrekte 1 medya molası (60, 75, 90 veya 100 saniye) uygulanabilir. Çeyreğin bitimine 5:00 dakika veya daha az süre kaldığında ilk düdükte medya molası verilir."
                }
            ]
        },

        # =========================================================================
        # EK F – ANLIK TEKRAR SİSTEMİ (APPENDIX F – INSTANT REPLAY SYSTEM)
        # =========================================================================
        {
            "ek_kodu": "EK F",
            "ek_adi": "Anlık Tekrar Sistemi (IRS)",
            "ingilizce_ek_adi": "Instant Replay System (IRS)",
            "2026_degisiklik_durumu": "Önemli Değişiklik (F.3.2 altında son 2 dakikada topu oyuna sokma faulünde topun elden çıkıp çıkmadığının incelenmesi; F.3.3 altında faul sonrası sayıya giden topa/aksama müdahale incelemesi eklendi; HCC kuralları güncellendi).",
            "bolumler": [
                {
                    "bolum_kodu": "F.1",
                    "baslik": "Tanım ve Yetki",
                    "metin": "Anlık Tekrar Sistemi (IRS), hakemlerin video ekranından pozisyonları tekrar izleyerek kararlarını doğrulamak veya düzeltmek için kullandıkları çalışma yöntemidir. Başhakem maç kağıdını imzalayana kadar IRS kullanılabilir."
                },
                {
                    "bolum_kodu": "F.2",
                    "baslik": "İnceleme Prosedürü",
                    "metin": "İlk karar sahada verilmiş olmalıdır. Hakemlerin ilk kararı, yalnızca IRS incelemesi açık ve kesin görsel kanıt sağladığında düzeltilebilir."
                },
                {
                    "bolum_kodu": "F.3.1",
                    "baslik": "Çeyrek veya Uzatma Periyodu Sonunda İnceleme",
                    "metin": "1) Başarılı bir sahadan atışın periyot bitiminden önce elden çıkıp çıkmadığı; 2) Şut atan oyuncunun saha dışı ihlali, şut saati ihlali, 8 saniye ihlali veya faul durumunda oyun saatinde ne kadar süre kalacağı incelenebilir."
                },
                {
                    "bolum_kodu": "F.3.2",
                    "baslik": "Dördüncü Çeyreğin ve Her Uzatmanın Son 2:00 Dakikasında İnceleme",
                    "metin": "1) Başarılı bir atışın şut saati sinyalinden önce elden çıkıp çıkmadığı; 2) Atış durumu dışındaki bir faulde oyun/şut saatinin dolup dolmadığı, atış halinin başlayıp başlamadığı; 3) Topun oyuna sokulması sırasında savunma takımı faul yaptığında topun hala topu oyuna sokan oyuncunun elinde olup olmadığı (YENİ 2026); 4) Sayıya giden topa müdahale veya aksama müdahale ihlalinin doğru tespit edilip edilmediği; 5) Topun saha dışına çıkmasına neden olan oyuncunun tespiti."
                },
                {
                    "bolum_kodu": "F.3.3",
                    "baslik": "Oyunun Herhangi Bir Anında Yapılabilecek İncelemeler",
                    "metin": "1) Başarılı atışın 2 veya 3 sayılık bölgeden atılıp atılmadığı; 2) Başarısız atışta faul yapıldığında 2 mi 3 mü serbest atış verileceği; 3) Bir faul meydana geldikten sonra sayıya giden topa veya aksama müdahale ihlali olup olmadığı (YENİ 2026); 4) Bir kişisel, oyunun akışını bozan, kasti veya diskalifiye edici faulün kriterleri karşılayıp karşılamadığı, faulün yükseltilmesi, indirilmesi veya teknik faule dönüştürülmesi; 5) Bir teknik faulün oyunun akışını bozan, kasti veya diskalifiye edici faul sayılıp sayılmayacağı; 6) Kategori 1 veya Kategori 2 düzeltilebilir hatanın meydana gelip gelmediği; 7) Oyun/şut saati arızasında saatlerin ne kadar düzeltileceği; 8) Doğru serbest atış atıcısının tespiti; 9) Şiddet eylemleri ve kavgaya katılanların tespiti."
                },
                {
                    "bolum_kodu": "F.4",
                    "baslik": "Başantrenör İtiraz Hakkı (Head Coach's Challenge - HCC)",
                    "metin": "Başantrenör maçın herhangi bir anında IRS incelemesi talep edebilir. F.3.1 ve F.3.2'deki zaman kısıtlamaları HCC için geçerli değildir; oyunun herhangi bir anında talep edilebilir."
                }
            ]
        }
    ]

    return rules, appendices

def build_full_text_and_json():
    rules, appendices = get_rules_data()

    # Calculate statistics
    total_articles = sum(len(r["maddeler"]) for r in rules)
    total_clauses = sum(len(m["fikralar"]) for r in rules for m in r["maddeler"])
    total_appendices = len(appendices)
    total_appendix_sections = sum(len(a["bolumler"]) for a in appendices)

    output_data = {
        "surum": "2026 v1.1",
        "belge_adi": "FIBA Resmi Basketbol Kuralları 2026",
        "ingilizce_belge_adi": "FIBA Official Basketball Rules 2026 (OBR 2026 v1.1)",
        "gecerlilik_tarihi": "1 Ekim 2026",
        "onay_bilgisi": "FIBA Merkez Kurulu tarafından 23 Nisan 2026'da Berlin, Almanya'da onaylanmıştır.",
        "turkce_cevirmen_ve_uyarlayan": "Türkiye Basketbol Federasyonu (TBF) / Merkez Hakem Kurulu (MHK) Standartlarına Uygun Resmi Terminoloji",
        "ozet_istatistikler": {
            "toplam_kural_sayisi": len(rules),
            "toplam_madde_sayisi": total_articles,
            "toplam_fikra_sayisi": total_clauses,
            "toplam_ek_sayisi": total_appendices,
            "toplam_ek_bolum_sayisi": total_appendix_sections
        },
        "kurallar": rules,
        "ekler": appendices
    }

    # Save primary JSON file
    json_path = "data/fiba_resmi_basketbol_kurallari_2026.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)
    print(f"JSON verisi olusturuldu: {json_path}")

    # Build RAG-compatible plain text document
    rag_text_lines = []
    rag_text_lines.append("FIBA RESMİ BASKETBOL KURALLARI 2026")
    rag_text_lines.append("Geçerlilik Tarihi: 1 Ekim 2026 (Sürüm 1.1)")
    rag_text_lines.append("Kaynak: FIBA Merkez Kurulu & Türkiye Basketbol Federasyonu\n")

    for r in rules:
        rag_text_lines.append(f"\n=======================================================")
        rag_text_lines.append(f"KURAL {r['kural_no']} - {r['kural_adi'].upper()}")
        rag_text_lines.append(f"({r['ingilizce_kural_adi']})")
        rag_text_lines.append(f"=======================================================\n")

        for m in r["maddeler"]:
            rag_text_lines.append(f"\nMADDE {m['madde_no']} - {m['madde_adi'].upper()}")
            rag_text_lines.append(f"İngilizce Karşılığı: {m['ingilizce_madde_adi']}")
            rag_text_lines.append(f"2024 Karşılığı: Madde {m['2024_karsiligi_madde_no']}")
            rag_text_lines.append(f"2026 Durumu: {m['2026_degisiklik_durumu']}\n")

            for f in m["fikralar"]:
                rag_text_lines.append(f"{f['fikra_no']} {f['baslik']}")
                rag_text_lines.append(f"{f['metin']}\n")

            if m.get("cezalar"):
                rag_text_lines.append("CEZASI:")
                for c in m["cezalar"]:
                    rag_text_lines.append(f"- {c}")
                rag_text_lines.append("")

    for a in appendices:
        rag_text_lines.append(f"\n=======================================================")
        rag_text_lines.append(f"{a['ek_kodu']} - {a['ek_adi'].upper()}")
        rag_text_lines.append(f"({a['ingilizce_ek_adi']})")
        rag_text_lines.append(f"2026 Değişiklik Durumu: {a['2026_degisiklik_durumu']}")
        rag_text_lines.append(f"=======================================================\n")

        for b in a["bolumler"]:
            rag_text_lines.append(f"{b['bolum_kodu']} - {b['baslik']}")
            rag_text_lines.append(f"{b['metin']}\n")

    rag_path = "data/fiba_2026_kurallari_kaynakca.txt"
    with open(rag_path, "w", encoding="utf-8") as f:
        f.write("\n".join(rag_text_lines))
    print(f"RAG Kaynakca metni olusturuldu: {rag_path}")

    # Build comparison JSON (2024 vs 2026 cross-reference mapping)
    comparison_data = {
        "karsilastirma_basligi": "2024 - 2026 FIBA Resmi Basketbol Kuralları Madde Haritası ve Değişiklik Özeti",
        "toplam_madde_2024": 50,
        "toplam_madde_2026": 51,
        "onemli_yenilikler": [
            {
                "alan": "Madde 1.1 (Tanımlar)",
                "degisiklik": "'Komiser' teriminin her durumda aynı zamanda 'Teknik Delege' anlamına geldiği resmi kural metnine eklendi."
            },
            {
                "alan": "Madde 2.5 (Saha Çizgileri)",
                "degisiklik": "Çizgi ve saha alanı renklerinde yüksek kontrastı korumak şartıyla etkinlik markalama esnekliği getirildi."
            },
            {
                "alan": "Madde 4.3 (Formalar ve Çoraplar)",
                "degisiklik": "Çorapların görünür olma zorunluluğu kaldırıldı, tüm takım için aynı hakim renkte olma kuralı korundu."
            },
            {
                "alan": "Madde 15 (Atış Halindeki Oyuncu)",
                "degisiklik": "15.1.2 - 15.1.8 ile hareketli/sıçrayarak ve potaya penetrasyon şutları detaylandırıldı. Çeyrek ve şut saati sonu hariç geri sahadan yapılan atışlar atış hali dışına çıkarıldı. Faul sonrası pas vermenin atış halini bitirdiği kesinleştirildi."
            },
            {
                "alan": "Madde 33.17 (Oyunun Geciktirilmesi)",
                "degisiklik": "Oyunun geciktirilmesi eylemleri ve uyarı sistemi eklendi."
            },
            {
                "alan": "Madde 36 (Teknik Faul)",
                "degisiklik": "Kategori 1 (davranışsal/idari) ve Kategori 2 (oyun geciktirme) olarak ayrıldı. Oyuncu diskalifiyesi 2 Kategori 1 teknik, 2 kasti veya 1 Kategori 1 teknik + 1 kasti olarak güncellendi."
            },
            {
                "alan": "Madde 37 (Oyunun Akışını Bozan Faul - Disruptive Foul)",
                "degisiklik": "YENİ KURAL. Eski sportmenlik dışı faulün taktiksel/hafif boyutu (hızlı hücum durdurma, süre durdurma taktiği, arkadan/yandan açık yol müdahalesi) buraya alındı. Maçtan diskalifiye (GD) birikimine dahil edilmez! Maç kağıdına 'DI' olarak işlenir."
            },
            {
                "alan": "Madde 38 (Kasti Faul - Flagrant Foul)",
                "degisiklik": "YENİ KURAL. Eski sportmenlik dışı faulün ağır, sert, basketbol dışı ve tehlikeli boyutu buraya alındı. Maçtan diskalifiye (GD) birikimine dahil edilir! Maç kağıdına 'FL' olarak işlenir."
            },
            {
                "alan": "Madde 39-51 (Madde Kayması)",
                "degisiklik": "Madde 37 ve 38'in ayrılmasıyla Diskalifiye Edici Faul (Madde 39), Kavga (Madde 40), Faul Limitleri (Madde 41), Takım Faulleri (Madde 42), Özel Durumlar (Madde 43), Serbest Atışlar (Madde 44), Düzeltilebilir Hatalar (Madde 45), Hakemler ve Komiser (Madde 46), Başhakem (Madde 47), Hakemler (Madde 48), Sayı Görevlisi (Madde 49), Saat Görevlisi (Madde 50), Şut Saati Görevlisi (Madde 51) olarak birer numara ileri kaydırıldı."
            },
            {
                "alan": "Ek A (Hakem İşaretleri)",
                "degisiklik": "Oyunun geciktirilmesi uyarısı, Oyunun akışını bozan faul (DI) ve Kasti faul (FL) işaretleri eklendi."
            },
            {
                "alan": "Ek B (Maç Kağıdı)",
                "degisiklik": "DI, FL, T (Kat 1 ve Kat 2), C, B, BD işaretleri ve diskalifiyeye neden olan faulün daire (yuvarlak) içine alınması kuralı getirildi."
            },
            {
                "alan": "Ek D.5.2 (Takımların Sıralaması)",
                "degisiklik": "Turnuva eleme turlarında elenen 5-8, 9-12 ve 13-16 sıralama kriterleri (sanal grup, galibiyet ve toplam averaj) eklendi."
            },
            {
                "alan": "Ek F (Anlık Tekrar Sistemi)",
                "degisiklik": "F.3.2 (son 2 dakikada topu oyuna sokma faulü elden çıkış kontrolü) ve F.3.3 (faul sonrası sayıya giden topa/aksama müdahale kontrolü) eklendi."
            }
        ],
        "madde_eslestirme_tablosu": [
            {"madde_2026": 1, "madde_2024": 1, "baslik_tr": "Tanımlar", "durum": "Güncellendi"},
            {"madde_2026": 2, "madde_2024": 2, "baslik_tr": "Saha", "durum": "Güncellendi"},
            {"madde_2026": 3, "madde_2024": 3, "baslik_tr": "Donanım", "durum": "Korundu"},
            {"madde_2026": 4, "madde_2024": 4, "baslik_tr": "Takımlar", "durum": "Güncellendi"},
            {"madde_2026": 5, "madde_2024": 5, "baslik_tr": "Oyuncular: Sakatlanma ve yardım", "durum": "Korundu"},
            {"madde_2026": 6, "madde_2024": 6, "baslik_tr": "Kaptan: Görevleri ve yetkileri", "durum": "Korundu"},
            {"madde_2026": 7, "madde_2024": 7, "baslik_tr": "Başantrenör ve birinci yardımcı antrenör: Görevleri ve yetkileri", "durum": "Korundu"},
            {"madde_2026": 8, "madde_2024": 8, "baslik_tr": "Oyun süresi, berabere skor ve uzatma periyotları", "durum": "Korundu"},
            {"madde_2026": 9, "madde_2024": 9, "baslik_tr": "Bir çeyreğin, uzatma periyodunun veya oyunun başlaması ve sona ermesi", "durum": "Korundu"},
            {"madde_2026": 10, "madde_2024": 10, "baslik_tr": "Topun durumu", "durum": "Korundu"},
            {"madde_2026": 11, "madde_2024": 11, "baslik_tr": "Bir oyuncunun ve hakemin yeri", "durum": "Korundu"},
            {"madde_2026": 12, "madde_2024": 12, "baslik_tr": "Hava atışı ve sırayla topa sahip olma", "durum": "Korundu"},
            {"madde_2026": 13, "madde_2024": 13, "baslik_tr": "Topla nasıl oynanır", "durum": "Korundu"},
            {"madde_2026": 14, "madde_2024": 14, "baslik_tr": "Topun kontrolü", "durum": "Korundu"},
            {"madde_2026": 15, "madde_2024": 15, "baslik_tr": "Atış halindeki oyuncu", "durum": "Önemli Değişiklik"},
            {"madde_2026": 16, "madde_2024": 16, "baslik_tr": "Sayı: Ne zaman yapılır ve değeri", "durum": "Korundu"},
            {"madde_2026": 17, "madde_2024": 17, "baslik_tr": "Topun oyuna sokulması", "durum": "Korundu"},
            {"madde_2026": 18, "madde_2024": 18, "baslik_tr": "Mola", "durum": "Korundu"},
            {"madde_2026": 19, "madde_2024": 19, "baslik_tr": "Oyuncu değişikliği", "durum": "Korundu"},
            {"madde_2026": 20, "madde_2024": 20, "baslik_tr": "Hükmen mağlubiyet", "durum": "Korundu"},
            {"madde_2026": 21, "madde_2024": 21, "baslik_tr": "Kendiliğinden yenilgi", "durum": "Korundu"},
            {"madde_2026": 22, "madde_2024": 22, "baslik_tr": "İhlaller", "durum": "Korundu"},
            {"madde_2026": 23, "madde_2024": 23, "baslik_tr": "Saha dışındaki oyuncu ve saha dışındaki top", "durum": "Korundu"},
            {"madde_2026": 24, "madde_2024": 24, "baslik_tr": "Dripling", "durum": "Korundu"},
            {"madde_2026": 25, "madde_2024": 25, "baslik_tr": "Hatalı yürüme", "durum": "Korundu"},
            {"madde_2026": 26, "madde_2024": 26, "baslik_tr": "3 saniye", "durum": "Korundu"},
            {"madde_2026": 27, "madde_2024": 27, "baslik_tr": "Yakından savunulan oyuncu", "durum": "Korundu"},
            {"madde_2026": 28, "madde_2024": 28, "baslik_tr": "8 saniye", "durum": "Korundu"},
            {"madde_2026": 29, "madde_2024": 29, "baslik_tr": "Şut saati", "durum": "Korundu"},
            {"madde_2026": 30, "madde_2024": 30, "baslik_tr": "Topun geri sahaya dönmesi", "durum": "Korundu"},
            {"madde_2026": 31, "madde_2024": 31, "baslik_tr": "Sayıya giden topa müdahale ve aksama müdahale", "durum": "Korundu"},
            {"madde_2026": 32, "madde_2024": 32, "baslik_tr": "Fauller", "durum": "Korundu"},
            {"madde_2026": 33, "madde_2024": 33, "baslik_tr": "Temas: Genel ilkeler", "durum": "Güncellendi"},
            {"madde_2026": 34, "madde_2024": 34, "baslik_tr": "Kişisel faul", "durum": "Korundu"},
            {"madde_2026": 35, "madde_2024": 35, "baslik_tr": "Karşılıklı faul", "durum": "Korundu"},
            {"madde_2026": 36, "madde_2024": 36, "baslik_tr": "Teknik faul", "durum": "Önemli Değişiklik"},
            {"madde_2026": 37, "madde_2024": "YENİ (37)", "baslik_tr": "Oyunun akışını bozan faul (Disruptive foul)", "durum": "YENİ KURAL"},
            {"madde_2026": 38, "madde_2024": "YENİ (37)", "baslik_tr": "Kasti faul (Flagrant foul)", "durum": "YENİ KURAL"},
            {"madde_2026": 39, "madde_2024": 38, "baslik_tr": "Diskalifiye edici faul", "durum": "Numara Kayması"},
            {"madde_2026": 40, "madde_2024": 39, "baslik_tr": "Kavga", "durum": "Numara Kayması"},
            {"madde_2026": 41, "madde_2024": 40, "baslik_tr": "Oyuncu/Başantrenör faul limitleri ve oyundan diskalifiye", "durum": "Numara Kayması & Güncellendi"},
            {"madde_2026": 42, "madde_2024": 41, "baslik_tr": "Takım faulleri: Cezası", "durum": "Numara Kayması"},
            {"madde_2026": 43, "madde_2024": 42, "baslik_tr": "Özel durumlar", "durum": "Numara Kayması"},
            {"madde_2026": 44, "madde_2024": 43, "baslik_tr": "Serbest atışlar", "durum": "Numara Kayması"},
            {"madde_2026": 45, "madde_2024": 44, "baslik_tr": "Düzeltilebilir hatalar", "durum": "Numara Kayması & Güncellendi"},
            {"madde_2026": 46, "madde_2024": 45, "baslik_tr": "Hakemler, masa görevlileri ve komiser", "durum": "Numara Kayması"},
            {"madde_2026": 47, "madde_2024": 46, "baslik_tr": "Başhakem: Görevleri ve yetkileri", "durum": "Numara Kayması"},
            {"madde_2026": 48, "madde_2024": 47, "baslik_tr": "Hakemler: Görevleri ve yetkileri", "durum": "Numara Kayması"},
            {"madde_2026": 49, "madde_2024": 48, "baslik_tr": "Sayı görevlisi ve yardımcı sayı görevlisi: Görevleri", "durum": "Numara Kayması & Güncellendi"},
            {"madde_2026": 50, "madde_2024": 49, "baslik_tr": "Saat görevlisi: Görevleri", "durum": "Numara Kayması & Güncellendi"},
            {"madde_2026": 51, "madde_2024": 50, "baslik_tr": "Şut saati görevlisi: Görevleri", "durum": "Numara Kayması"}
        ]
    }

    comp_path = "data/fiba_2026_kural_degisiklikleri_ve_karsilastirma.json"
    with open(comp_path, "w", encoding="utf-8") as f:
        json.dump(comparison_data, f, ensure_ascii=False, indent=2)
    print(f"Karsilastirma JSON'i olusturuldu: {comp_path}")

if __name__ == "__main__":
    build_full_text_and_json()
