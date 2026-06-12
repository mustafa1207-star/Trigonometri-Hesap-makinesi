import math

# Kullanıcıdan derece cinsinden açı değeri al
angle_degrees = float(input("Açı değerini derece cinsinden girin: "))

# Açıyı radyana çevir
angle_radians = math.radians(angle_degrees)

# Trigonometrik fonksiyonları hesapla
sin_value = math.sin(angle_radians)
cos_value = math.cos(angle_radians)
tan_value = math.tan(angle_radians)

# Kotanjant, sekant ve kosekant için kontrol ekle
cot_value = 1 / tan_value if tan_value != 0 else float('inf')
sec_value = 1 / cos_value if cos_value != 0 else float('inf')
csc_value = 1 / sin_value if sin_value != 0 else float('inf')

# Sonuçları yazdır
print(f"Sinüs: {sin_value}")
print(f"Kosinüs: {cos_value}")
print(f"Tanjant: {tan_value}")
print(f"Kotanjant: {cot_value}")
print(f"Sekant: {sec_value}")
print(f"Kosekant: {csc_value}")
