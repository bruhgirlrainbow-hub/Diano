class Seq:
    def __init__(self, zagolovok, dannye):
        self.zagolovok = zagolovok
        self.dannye = dannye.strip().upper()

    def vyvod(self):
        print("Заголовок:", self.zagolovok)
        print("Длина:", len(self.dannye))
        simv = set(self.dannye)
        nukleo = set("ATGCUN")
        allo = simv - nukleo
        
        if not allo:
            print("Тип: нуклеотидный")
        else:
            print("Тип: белковый")

class FastaReader:
    def __init__(self, putf):
        self.putf = putf

    def pformat(self):
        with open(self.putf, 'r') as f:
            line1 = f.readline().strip()
            if line1.startswith('>'):
                print("все норм! это фаста")
            else:
                print("не фаста((")

    def chitat(self):
        name = None
        fragmenty = []

        with open(self.putf, 'r') as f:
            for stroka in f:
                stroka = stroka.strip()
                if not stroka:
                    continue
                
                if stroka.startswith('>'):
                    if name:
                        yield Seq(name, "".join(fragmenty))
                    
                    name = stroka[1:]
                    fragmenty = []
                else:
                    fragmenty.append(stroka)
            
            if name:
                yield Seq(name, "".join(fragmenty))

if __name__ == "__main__":
    put_k_failu = "vstav_svoi_put_tut.fasta" 
    reader = FastaReader(put_k_failu)
    reader.pformat()
    for zapis in reader.chitat():
        zapis.vyvod()
