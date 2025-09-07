import utime as time  #ikhwan
from machine import Pin, I2C
import urequests as requests
import BME280

i2c_bme280 = I2C(scl=Pin(22), sda=Pin(21), freq=100000)

device_dev_id = 'ikhwansyafiq@ikhwnsyfiq'
url_favoriot = 'https://apiv2.favoriot.com/v2/streams/'
apikey_favoriot = 'PDwvY6bLtrT97e35u3DvW7qRDtUXM2UF'

apikey_webhooks = 'buq1tq506JsVOlphLrl8wdKCIdbnq_YWU9p0RU0RdGc'
url_webhooks = 'https://maker.ifttt.com/trigger/BME280_B01_2022/with/key/buq1tq506JsVOlphLrl8wdKCIdbnq_YWU9p0RU0RdGc'

apikey_yosof = 'pUIoTSi1138' #fikri
url_yosof = 'http://yosof.net/aplikasi/iotsi/new-sensor/api.php'

apikey_thingspeak = 'U3XU16CV0USSLBLQ'

bme280_sensor=BME280.BME280(i2c=i2c_bme280)

ledred = Pin(2,Pin.OUT)
ledblue = Pin(33,Pin.OUT)
ledgreen = Pin(32,Pin.OUT)

ledred.off()
ledblue.off()
ledgreen.off()

while True:

    Temperature = float(bme280_sensor.temperature[:-1]) #ikhwan
    Humidity = float(bme280_sensor.humidity[:-1])
    Pressure = float(bme280_sensor.pressure[:-3])
    print("---------------------------------------------------------------")
    print("The temperature is %0.2f Degree Celcius" %Temperature)
    print("The humidity is %0.2f %%" %Humidity)
    print("The pressure is %0.2f hPA" %Pressure)
    Fahrenheit = ( Temperature * 1.8 ) + 32
    print("The temperature %0.2f in Fahrenheit" %Fahrenheit)
    print("\n\n")

    if Temperature < 25:
        ledred.on()
        ledblue.off()
        ledgreen.off()
        if Humidity < 80:
            print("Cool and Dry")
    elif Temperature < 25:
        ledred.on()
        ledblue.off()
        ledgreen.off()
        if Humidity > 80:
            print("Cool and Humid")
    elif (Temperature >= 25 and Temperature <= 30):
        ledred.on()
        ledblue.on()
        ledgreen.off()
        if Humidity < 80:
            print("Acceptable")
    elif (Temperature >= 25 and Temperature <= 30):
        ledred.on()
        ledblue.on()
        ledgreen.off()
        if  Humidity > 80:
            print("Uncomfortable")
    elif Temperature > 30:
        ledred.on()
        ledblue.on()
        ledgreen.on()
        if  Humidity < 80:
            print("Hot and Dry")
    elif Temperature > 30:
        ledred.on()
        ledblue.on()
        ledgreen.on()
        if Humidity > 80:
            print("Hot and Humid")    
    else:
        print("Error Reading") #fikri
    print()
    print("======================================")


    readings_favoriot = {
        "device_developer_id" : device_dev_id,
        "data":{ 
            "value1" : Temperature,
            "value2" : Humidity,
            "value3" : Pressure
        }
    }

    readings_webhooks = {
        'value1' : Temperature,
        'value2' : Humidity,
        'value3' : Pressure
    }

    readings_yosof = {
        'apikey' : apikey_yosof,
        'value1' : Temperature,
        'value2' : Humidity,
        'value3' : Pressure
    }

    readings_thingspeak = {
        'field1' : Temperature,
        'field2' : Humidity,
        'field3' : Pressure,
        'field4' : Fahrenheit
    }

    request_headers = {
    'apikey': apikey_favoriot,
    'content-type': "application/json",
    }

    response_webhooks = requests.post(url_webhooks,json=readings_webhooks,headers=request_headers) #ikhwan 
    print(response_webhooks.text)
    print(response_webhooks.status_code)
    print("======================================")
    response_favoriot = requests.post(url_favoriot,json=readings_favoriot,headers=request_headers)
    print(response_favoriot.text)
    print(response_favoriot.status_code)
    print("======================================")
    response_yosof = requests.post(url_yosof,json=readings_yosof,headers=request_headers)
    print(response_yosof.text)
    print(response_yosof.status_code)
    print("======================================")
    response_thingspeak = requests.post('https://api.thingspeak.com/update?api_key=' + apikey_thingspeak,json=readings_thingspeak,headers=request_headers)
    print(response_thingspeak.text)
    print(response_thingspeak.status_code)
    time.sleep(2)