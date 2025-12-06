# preprocess.py
from underthesea import word_tokenize

def preprocess_text(text: str) -> str:
    if not text or text.strip() == "":
        return ""

    # Chuyển chữ thường
    text = text.lower().strip()

    # Tokenize: Nếu dùng DistilBERT (multilingual), nên bỏ format="text"
    # vì model này không được train với dấu gạch nối (ví dụ: học_sinh).
    # Tuy nhiên, nếu bạn giữ nguyên format="text" thì code vẫn chạy nhưng độ chính xác có thể giảm nhẹ.
    # Ở đây mình giữ word_tokenize nhưng trả về chuỗi thường cho an toàn với DistilBERT.
    tokens = word_tokenize(text) # Trả về list ['hôm', 'nay', ...]
    text = " ".join(tokens)

    # Cắt câu nếu quá dài (Tính theo từ, không phải ký tự)
    # 50 ký tự là quá ngắn, mình sửa thành 50 từ (words)
    words = text.split()
    if len(words) > 50:
        text = " ".join(words[:50])

    return text