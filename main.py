class Kitob:
    def __init__(self, nom, muallif):
        self.nom = nom
        self.muallif = muallif

class Kutubxona:
    def __init__(self, nomi):
        self.nomi = nomi
        self.kitoblar = []
    
    def kitob_qosh(self, kitob):
        self.kitoblar.append(kitob)
        print(f"✅ '{kitob.nom}' kitobi qo‘shildi.")
    
    def muallif_kitoblari(self, muallif):
        result = [k for k in self.kitoblar if k.muallif.lower() == muallif.lower()]
        print(f"\n📚 {muallif} muallifining kitoblari:")
        for kitob in result:
            print(f"• {kitob.nom}")
        return result

# Test
k = Kutubxona("Markaziy Kutubxona")
k.kitob_qosh(Kitob("Python OOP", "Mark Lutz"))
k.kitob_qosh(Kitob("Clean Code", "Robert Martin"))
k.kitob_qosh(Kitob("Python OOP", "Guido van Rossum"))
k.muallif_kitoblari("Mark Lutz")
