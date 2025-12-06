# test_engine.py
from nlp_engine import SentimentEngine

# Khởi tạo Engine (Sẽ tải model PhoBERT, chỉ chạy một lần)
engine = SentimentEngine()

# Danh sách các câu test và nhãn mong muốn (GROUND TRUTH)
test_cases = [
    # POSITIVE (Tích cực) - Kỳ vọng: POSITIVE
    ("Hôm nay tôi rất vui và hào hứng với dự án mới.", "POSITIVE"),
    ("Món ăn ở đây ngon tuyệt vời, không có gì để chê.", "POSITIVE"),
    ("Bạn làm bài báo cáo rất tốt, tôi thực sự ấn tượng.", "POSITIVE"),
    ("Tuyệt vời! Cuối cùng tôi cũng mua được chiếc xe mơ ước.", "POSITIVE"),

    # NEGATIVE (Tiêu cực) - Kỳ vọng: NEGATIVE
    ("Tôi cực kỳ thất vọng về chất lượng dịch vụ của công ty này.", "NEGATIVE"),
    ("Cà phê quá tệ, nhạt và đắng, tôi sẽ không quay lại.", "NEGATIVE"),
    ("Bộ phim này thật nhàm chán, tôi đã ngủ gật giữa chừng.", "NEGATIVE"),

    # NEUTRAL (Trung tính) - Kỳ vọng: NEUTRAL
    ("Hồ sơ sẽ được gửi đi trong ngày mai.", "NEUTRAL"),
    ("Thông tin cá nhân được lưu trữ ở ổ đĩa D.", "NEUTRAL"),
    ("Tôi không chắc chắn về quyết định này lắm.", "NEUTRAL"),
]

print("-" * 50)
print("BẮT ĐẦU CHẠY 10 TEST CASES")
print("-" * 50)

correct_count = 0
total_cases = len(test_cases)

for sentence, expected_sentiment in test_cases:
    # Gọi hàm phân loại
    result = engine.classify(sentence)

    # Lấy nhãn thực tế
    actual_sentiment = result["sentiment"]
    score = result["score"]

    # Kiểm tra kết quả
    is_correct = actual_sentiment == expected_sentiment

    if is_correct:
        correct_count += 1
        status = "✅ ĐÚNG"
    else:
        status = "❌ SAI"

    # In kết quả chi tiết
    print(f"[{status}] - Câu: '{sentence}'")
    print(f"  - Dự đoán: {actual_sentiment} (Score: {score:.4f})")
    print(f"  - Kỳ vọng: {expected_sentiment}")
    print("-" * 50)

# Tính và in Độ chính xác cuối cùng
accuracy = (correct_count / total_cases) * 100

print(f"\n✨ KẾT QUẢ CUỐI CÙNG:")
print(f"  - Số câu đúng: {correct_count}/{total_cases}")
print(f"  - Độ chính xác: {accuracy:.2f}%")
print(f"  - Yêu cầu đồ án: >= 65%")

if accuracy >= 65:
    print("  => CHÚC MỪNG! Đồ án ĐẠT yêu cầu độ chính xác.")
else:
    print("  => CẢNH BÁO! Đồ án CHƯA ĐẠT yêu cầu độ chính xác. Cần kiểm tra lại ngưỡng điểm (0.8) trong nlp_engine.py.")