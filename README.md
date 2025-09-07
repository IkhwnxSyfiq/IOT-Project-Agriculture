# 🌱 IoT Agriculture Monitoring with BME280  

This project uses an **ESP32** and a **BME280 sensor** to measure **temperature, humidity, and pressure**, then sends the data to **four IoT platforms** for monitoring and automation:  

- 🌐 Favoriot  
- 🔗 IFTTT Webhooks  
- 🖥️ Yosof API  
- 📊 ThingSpeak  

The system also provides **LED indicators** to show environmental conditions, making it useful for agriculture and greenhouse applications.  

---

## 🚀 Features  

- Read real-time **temperature, humidity, and pressure** using BME280  
- Convert temperature to **Celsius and Fahrenheit**  
- Send data to **4 IoT platforms simultaneously**  
- Visual feedback with LEDs:  
  - 🔴 Red = Cool  
  - 🔴🔵 Red + Blue = Acceptable / Uncomfortable  
  - 🔴🔵🟢 All = Hot  
- Prints sensor data and condition status to **Serial Monitor**  

---

## 🛠️ Hardware Requirements  

- ESP32 board  
- BME280 sensor (I2C mode)  
- 3 LEDs (Red, Blue, Green) + resistors  
- Jumper wires & breadboard  

---

## 🔌 Pin Connections  

| Component | ESP32 Pin |  
|-----------|-----------|  
| BME280 SCL | GPIO 22 |  
| BME280 SDA | GPIO 21 |  
| Red LED    | GPIO 2  |  
| Blue LED   | GPIO 33 |  
| Green LED  | GPIO 32 |  

---

## 📂 Installation  

1. Clone this repository:  
   ```bash
   git clone https://github.com/yourusername/iot-bme280-agriculture.git
   cd iot-bme280-agriculture
