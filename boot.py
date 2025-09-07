from time import sleep
import gc

gc.collect()
gc.mem_free()

ssid = 'Dorusx'          # ssid of your hotspot or wifi 
password = '11223344'         # password of your hotspot or wifi

def do_connect():
    import network
    sta_if = network.WLAN(network.STA_IF)
    if not sta_if.isconnected():
        print('connecting to network...')
        sta_if.active(True)
        sta_if.connect(ssid, password)
        while not sta_if.isconnected():
            print('waiting for connection...')
            sleep(0.5)
    print('network config:', sta_if.ifconfig())
  
do_connect()