from scapy.all import *
import os, pyfiglet

os.system("clear")
banner = pyfiglet.figlet_format("EXILE")
print(banner)

def snif(pkt):
    pkt.show()
def start():
    sc = sniff(prn = snif,timeout=5,iface="eth0", stop_filter= lambda x:x.haslayer(ICMP)) # "PRN" SAYESİNDE 5 SANİYE BOYUNCA GELEN TRAFİĞİ YAZDIRIYORUZ. "STOP_FILTER" SAYESİNDE DE "ICMP" PROTOKOLÜ GELDİĞİ ZAMAN TRAFİĞİ BİTİRİYORUZ
    wrpcap("output.pcap", sc) # bu komut sayesinde bu dinlemeyi (sniffing) kayıt altına alabiliyoruz yani dosya oluşturabiliyoruz.
def read():
    cap = rdpcap("output.pcap")
    for i in cap:
        i.show()

print("""
    1: sniff
    2: read
""")

x = input(">> ")

if x == "1":
    start()
elif x == "2":
    read()
else:
    print("Geçerli Bir Şey Giriniz!")
