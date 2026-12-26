print("===== MAY TINH =====")

a = int(input("Nhap so thu nhat: "))
b = int(input("Nhap so thu hai: "))

tong = a + b
hieu = a - b
tich = a * b
trungbinh = (a + b) / 2
if b != 0:
    thuong = a / b
    print("Thuong hai so la:", thuong)
else:
    print("Khong the chia cho 0")
print("Tong hai so la:", tong)
print("Hieu hai so la:", hieu)
print("Tich hai so la:", tich)
print("Trung binh cong hai so la:", trungbinh)
