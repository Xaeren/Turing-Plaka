class TuringMachine:
    def __init__(self, tape):
        self.tape = tape
        self.head = 0
        self.state = "q0"
        self.log = []
        self.finished = False
        self.result = None

        # Geçiş Tablosu: (Durum, Okunan Tipi) -> Sonraki Durum
        self.transitions = {
            ("q0", "digit"): "q1",
            ("q1", "digit"): "q2",
            ("q2", "upper"): "q3",
            ("q3", "upper"): "q4",
            ("q4", "digit"): "q5",
            ("q5", "digit"): "q6",
            ("q6", "digit"): "q7" 
        }

    def get_char_type(self, c):
        if c.isdigit(): return "digit"
        if c.isalpha() and c.isupper(): return "upper"
        return "invalid"

    def reject(self):
        self.state = "REJECT"
        self.log.append(("RED", "SONUÇ: RED"))
        self.finished = True
        self.result = "RED"

    def accept(self):
        self.state = "ACCEPT"
        self.log.append(("OK", "SONUÇ: KABUL"))
        self.finished = True
        self.result = "KABUL"

    def step(self):
        if self.finished: return self.result

        # Bant sonu (Boşluk/Blank) kontrolü
        if self.head >= len(self.tape):
            if self.state == "q7":
                return self.accept()
            else:
                return self.reject()

        c = self.tape[self.head]
        char_type = self.get_char_type(c)
        
        # Log tutma
        self.log.append(("INFO", f"Durum {self.state}, okunan: {c}"))

        # q7 durumu için özel kontrol (Bant sonu boşluk olmalı)
        if self.state == "q7":
            return self.reject() # q7'de hala karakter varsa RED

        # Tabloya göre geçiş
        next_state = self.transitions.get((self.state, char_type))

        if next_state:
            self.state = next_state
            self.head += 1
            
            # Eğer q7'ye geçtik ve hemen ardından bant bitiyorsa loga boşluğu ekle
            if self.state == "q7" and self.head == len(self.tape):
                self.log.append(("INFO", f"Durum q7, okunan: boşluk"))
        else:
            self.reject()

        return None