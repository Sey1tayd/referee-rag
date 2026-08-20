from django import forms

PLACEHOLDER = (
    "Ör: 4. periyodun son dakikasında, A takımı oyuncusu faul çalınması üzerine "
    "hakeme doğru yürüyüp yüksek sesle itiraz etti ve elinin tersiyle topu "
    "tribüne fırlattı. Yedek kulübesinden antrenör de sahaya girdi."
)


class EventForm(forms.Form):
    event = forms.CharField(
        label="Müsabakada ne oldu?",
        widget=forms.Textarea(attrs={"rows": 7, "placeholder": PLACEHOLDER, "autofocus": True}),
        min_length=15,
        error_messages={"min_length": "Olayı biraz daha ayrıntılı anlatın (en az 15 karakter)."},
    )
    periyot = forms.CharField(label="Periyot / süre", required=False,
                              widget=forms.TextInput(attrs={"placeholder": "4. periyot 00:38"}))
    kisi = forms.CharField(label="İlgili kişi / sıfat", required=False,
                           widget=forms.TextInput(attrs={"placeholder": "oyuncu, antrenör, seyirci..."}))
    onceki_ceza = forms.CharField(label="Önceki cezalar", required=False,
                                  widget=forms.TextInput(attrs={"placeholder": "aynı maçta 1 teknik faul"}))
    top_k = forms.IntegerField(label="Getirilecek madde sayısı", required=False, min_value=3, max_value=20,
                               widget=forms.NumberInput(attrs={"placeholder": "8"}))

    def context_data(self):
        d = self.cleaned_data
        return {
            k: v
            for k, v in {
                "Periyot/süre": d.get("periyot"),
                "İlgili kişi": d.get("kisi"),
                "Önceki cezalar": d.get("onceki_ceza"),
            }.items()
            if v
        }
