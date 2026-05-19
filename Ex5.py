#input
patient_name = input("Vui lòng nhập họ và tên bệnh nhân (VD: Nguyen Van A): ").strip()
patient_age = int(input("Vui lòng nhập tuổi của bệnh nhân bằng số (VD: 45): ").strip())
spo2_level = int(input("Vui lòng nhập nồng độ oxy trong máu SpO2 (%) (VD: 98): ").strip())
heart_rate = int(input("Vui lòng nhập nhịp tim của bệnh nhân (nhịp/phút) (VD: 85): ").strip())
has_insurance = input("Bệnh nhân có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ").strip().lower()
#validate
if spo2_level < 90 or heart_rate > 120:
    triage_result = "Báo động ĐỎ (Cấp cứu khẩn)"
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    triage_result = "Báo động VÀNG (Theo dõi sát)"
else:
    triage_result = "XANH (Khám thường)"

if patient_age < 6 or patient_age >= 80:
    medical_fee = 0
elif has_insurance == 'yes':
    medical_fee = 250000
else:
    medical_fee = 500000
#print
print("\n" + "="*40)
print("       PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("="*40)
print(f"Họ và tên bệnh nhân : {patient_name}")
print(f"Tuổi                : {patient_age}")
print(f"Chỉ số sinh tồn     : SpO2: {spo2_level}% | Nhịp tim: {heart_rate} bpm")
print(f"Bảo hiểm Y tế       : {'Có' if has_insurance == 'yes' else 'Không'}")
print("-" * 40)
print(f"PHÂN LUỒNG Y KHOA   : {triage_result}")
print(f"TẠM ỨNG VIỆN PHÍ    : {medical_fee:,} VNĐ")
print("="*40)
#In ra
print("\n" + "*"*40)
print("            SYSTEM LOGS")
print("*"*40)
print(f"patient_name  : {type(patient_name)}")
print(f"patient_age   : {type(patient_age)}")
print(f"spo2_level    : {type(spo2_level)}")
print(f"heart_rate    : {type(heart_rate)}")
print(f"has_insurance : {type(has_insurance)}")
print(f"triage_result : {type(triage_result)}")
print(f"medical_fee   : {type(medical_fee)}")
print("*"*40)