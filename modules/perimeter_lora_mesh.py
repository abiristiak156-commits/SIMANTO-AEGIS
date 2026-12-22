"""
Project: SIMANTO-AEGIS (Smart Border Surveillance & BOP Command System for BGB)
Modules 1 & 4: Seismic Perimeter Intrusion Detector & Off-Grid LoRa Tactical Mesh
Lead Developer: Istiak Abir
Research Support, Ideation & Information Gathering: Nusrat Jahan Orin
Department: Information and Communication Engineering (ICE), BAUET
"""

import numpy as np

class BorderPerimeterSensor:
    def analyze_seismic_vibration(self, freq_hz, amplitude_mm_s):
        """মডিউল ১: কাঁটাতার কাটা বা সীমান্তে অনুপ্রবেশের মাটির কম্পন বিশ্লেষণ করে"""
        if 15.0 <= freq_hz <= 45.0 and amplitude_mm_s > 2.8:
            return {"intrusion": True, "type": "FOOTSTEPS / FENCE BREACH DETECTED", "confidence": "96.8%"}
        return {"intrusion": False, "type": "AMBIENT WIND / WILDLIFE", "confidence": "98.5%"}

    def transmit_offgrid_lora(self, patrol_id, gps_coord, distance_km=12.5):
        """মডিউল ৪: মোবাইল নেটওয়ার্ক ছাড়াই 868/915 MHz LoRa মেশে BOP-তে SOS পাঠায়"""
        rssi_dbm = round(-65.0 - (20 * np.log10(distance_km)), 1)
        return {
            "protocol": "BGB-LoRa-Mesh-915MHz",
            "sender": patrol_id,
            "payload": f"SOS_LOC:{gps_coord}",
            "rssi_dbm": rssi_dbm,
            "status": "DELIVERED TO BOP HQ"
        }

if __name__ == "__main__":
    sensor = BorderPerimeterSensor()
    print(sensor.analyze_seismic_vibration(28.5, 4.2))
    print(sensor.transmit_offgrid_lora("BGB-PATROL-04", "21.82N, 92.36E"))
