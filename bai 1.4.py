km = float(input("Quãng đường (km): "))
phut = int(input("Thời gian (phút): "))

met = km * 1000
dam = km / 1.609344
toc_do = km / (phut / 60)

print(f"{met:.1f} m")
print(f"{dam:.2f} dặm")
print(f"Tốc độ trung bình: {toc_do:.2f} km/h")