# INPUT (3 chỉ số, số nguyên):
#   - age      : Tuổi bệnh nhân           | hợp lệ: >= 0
#   - sbp      : Huyết áp tâm thu (mmHg)  | hợp lệ: >= 0
#   - bsugar   : Đường huyết (mg/dL)      | hợp lệ: >= 0
#
# OUTPUT:
#   - "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"  khi TẤT CẢ 3 tiêu chí thỏa mãn đồng thời
#   - "TỪ CHỐI PHẪU THUẬT"        khi bất kỳ tiêu chí nào trượt
#   - "Dữ liệu nhập vào không hợp lệ" khi có chỉ số âm
#
# TIÊU CHÍ Y KHOA:
#   - age    < 75          (phải dưới 75 tuổi)
#   - 90 <= sbp <= 140     (huyết áp trong ngưỡng an toàn)
#   - bsugar < 150         (đường huyết dưới ngưỡng nguy hiểm)

# SO SÁNH 2 GIẢI PHÁP:
# Giải pháp 1 — Flat Logic (gộp điều kiện bằng "and"):
#   if age < 75 and 90 <= sbp <= 140 and bsugar < 150:
#       -> ĐỦ ĐIỀU KIỆN
#   else:
#       -> TỪ CHỐI
#
#   Ưu điểm : Ngắn gọn, dễ viết, đọc nhanh khi ít điều kiện.
#   Nhược điểm: Khi từ chối, không biết tiêu chí NÀO bị trượt
#               -> thông báo lỗi chung chung, kém giá trị y khoa.
#
# Giải pháp 2 — Nested If (điều kiện lồng nhau):
#   Kiểm tra từng tiêu chí độc lập, báo lỗi CỤ THỂ cho từng tiêu chí.
#
#   Ưu điểm : Thông báo lỗi chi tiết -> điều dưỡng biết ngay tiêu chí nào
#               cần xử lý -> giá trị y khoa cao hơn, an toàn hơn.
#   Nhược điểm: Dài hơn, thêm vài dòng code.

# CHỌN GIẢI PHÁP 2 — Nested If
# Lý do: Trong môi trường y tế, thông báo lỗi mơ hồ ("Từ chối") không
# đủ để điều dưỡng hành động. Biết chính xác "Huyết áp 160 vượt ngưỡng"
# quan trọng hơn nhiều so với tiết kiệm vài dòng code.
# Trade-off chấp nhận được: thêm ~10 dòng, đổi lại thông tin y khoa
# rõ ràng và khả năng mở rộng dễ dàng khi thêm tiêu chí mới.


AGE_MAX    = 75    # Tuổi tối đa được phép phẫu thuật
SBP_MIN    = 90    # Huyết áp tâm thu tối thiểu (mmHg)
SBP_MAX    = 140   # Huyết áp tâm thu tối đa (mmHg)
BSUGAR_MAX = 150   # Đường huyết tối đa (mg/dL)

def validate_inputs(age: int, sbp: int, bsugar: int) -> bool:
    """
    Kiểm tra dữ liệu âm (edge case).
    Bất kỳ chỉ số nào âm đều là lỗi nhập liệu, từ chối xét duyệt y khoa.
    """
    return age >= 0 and sbp >= 0 and bsugar >= 0


def screen_patient(age: int, sbp: int, bsugar: int) -> tuple:
    """
    Sàng lọc tiền phẫu thuật theo Nested If.
    Kiểm tra từng tiêu chí độc lập -> trả về (eligible: bool, reasons: list).
    reasons chứa lý do từ chối cụ thể (rỗng nếu đủ điều kiện).
    """
    reasons = []

    # Tiêu chí 1: Tuổi
    if age >= AGE_MAX:
        reasons.append(f"Tuổi {age} ≥ {AGE_MAX} (vượt giới hạn an toàn phẫu thuật)")

    # Tiêu chí 2: Huyết áp tâm thu — kiểm tra cả biên dưới lẫn biên trên
    if sbp < SBP_MIN:
        reasons.append(f"Huyết áp {sbp} mmHg < {SBP_MIN} mmHg (quá thấp, nguy cơ truỵ tim)")
    elif sbp > SBP_MAX:
        reasons.append(f"Huyết áp {sbp} mmHg > {SBP_MAX} mmHg (quá cao, nguy cơ xuất huyết)")

    # Tiêu chí 3: Đường huyết
    if bsugar >= BSUGAR_MAX:
        reasons.append(f"Đường huyết {bsugar} mg/dL ≥ {BSUGAR_MAX} mg/dL (nguy cơ biến chứng)")

    eligible = len(reasons) == 0
    return eligible, reasons


def print_result(name: str, age: int, sbp: int, bsugar: int,
                 eligible: bool, reasons: list):
    """In kết quả sàng lọc dạng phiếu điện tử."""
    print()
    print("=" * 58)
    print("     PHIẾU SÀNG LỌC TIỀN PHẪU THUẬT")
    print("   Khoa Tim mạch - BV 'Sức Khỏe Vàng'")
    print("=" * 58)
    print(f"  Bệnh nhân  : {name}")
    print(f"  Tuổi       : {age}")
    print(f"  Huyết áp   : {sbp} mmHg")
    print(f"  Đường huyết: {bsugar} mg/dL")
    print("-" * 58)

    if eligible:
        print("KẾT LUẬN: ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("KẾT LUẬN: TỪ CHỐI PHẪU THUẬT")
        print("Lý do:")
        for reason in reasons:
            print(f"    • {reason}")

    print("=" * 58)
    print()


def run():
    """Chương trình chính: nhập liệu -> kiểm tra -> sàng lọc -> in phiếu."""
    print()
    print("==== MODULE SÀNG LỌC TIỀN PHẪU THUẬT ====")
    print()

    name = input("Họ và tên bệnh nhân : ").strip()
    if not name:
        print("Dữ liệu nhập vào không hợp lệ")
        return

    try:
        age    = int(input("Tuổi               : "))
        sbp    = int(input("Huyết áp tâm thu   : "))
        bsugar = int(input("Đường huyết        : "))
    except ValueError:
        print("Dữ liệu nhập vào không hợp lệ")
        return

    # Kiểm tra số âm trước khi xét duyệt y khoa
    if not validate_inputs(age, sbp, bsugar):
        print("Dữ liệu nhập vào không hợp lệ")
        return

    eligible, reasons = screen_patient(age, sbp, bsugar)
    print_result(name, age, sbp, bsugar, eligible, reasons)


if __name__ == "__main__":
    run()