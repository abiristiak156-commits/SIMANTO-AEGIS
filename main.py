"""
Project: SIMANTO-AEGIS | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.perimeter_lora_mesh import BorderPerimeterSensor
from modules.uav_bop_command import BopCommandEngine

if __name__ == "__main__":
    perim = BorderPerimeterSensor()
    bop = BopCommandEngine()
    print("SEISMIC:", perim.analyze_seismic_vibration(28.5, 4.2))
    print("LORA MESH:", perim.transmit_offgrid_lora("BGB-PATROL-04", "21.82N, 92.36E"))
    print("HILL UAV:", bop.deploy_hill_uav_relay("BANDARBAN-SECTOR-3"))
    print("C-UAV:", bop.jam_smuggling_drone(2400))
    print("QRF DISPATCH:", bop.dispatch_nearest_qrf([12, 18], [{"name": "BOP-Thanchi", "xy": [9, 14]}]))
