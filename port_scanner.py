import socket

def Port_Kontrol(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)

    try:
        s.connect((ip, port))
        s.close()
        return True

    except OSError as e:
        print("Bağlantı hatası:", e)
        s.close()
        return False
    
def main():
    IP1=input("Hedef Giriniz:",).strip()
    print("Hedef:",IP1)
    Başlangıç_Portu=int(input("Başlangıç Port giriniz"))
    Bitiş_Portu=int(input("Bitiş Port giriniz"))
    print("Tarama Başlıyor...")
    acik_portlar=[]
    if Başlangıç_Portu > Bitiş_Portu:
        print("Hatalı Port Aralığı")
        return
    for i in range(Başlangıç_Portu,Bitiş_Portu +1):
        sonuc=Port_Kontrol(IP1,i)
        if sonuc == True:
            print(i,"Port Açık")
            acik_portlar.append(i)
    return acik_portlar

sonuc=main()
print(sonuc)

        
    
    
    

    
    
    
    
    
    



    

        
