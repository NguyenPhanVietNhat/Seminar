
# app.py
import streamlit as st
import pandas as pd
from nlp_engine import SentimentEngine
from db import SentimentDatabase

# --- 1. CSS CUSTOM TOÀN DIỆN (CHỈNH KÍCH THƯỚC CÁC TEXT CỤ THỂ) ---
st.markdown("""
<style>
    
    h4 {
        font-size: 30px !important; 
        color: #007bff;
        margin-bottom: 20px;
    }

    .stTextArea label {
        font-size: 30px !important;
        font-weight: bold;
    }
    .stTextArea textarea {
        font-size: 25px !important;
    }

    .stButton button {
        font-size: 30px !important;
        height: 50px; /* Tăng chiều cao nút cho cân đối */
    }

    .stAlert {
        font-size: 23px !important;
    }

    p, .stMarkdown {
        font-size: 25px !important;
    }

    
    /* ---  CSS CHO BẢNG LỊCH SỬ (HTML TABLE) --- */
    
    /* Tăng cỡ chữ cho tiêu đề cột (Header) */
    table th {
        font-size: 19px !important;
        background-color: #f0f2f6; /* Màu nền nhẹ cho tiêu đề */
        color: #31333F;
        font-weight: bold;
        padding: 12px !important;
        text-align: left;
    }
    
    /* Tăng cỡ chữ cho nội dung dòng (Cells) */
    table td {
        font-size: 19px !important; /* <-- ĐÂY LÀ CHỖ CHỈNH CỠ CHỮ BẢNG */
        padding: 12px !important;
        border-bottom: 1px solid #e6e9ef;
    }
    
    /* Căn chỉnh bảng full màn hình */
    table {
        width: 100% !important;
        border-collapse: collapse;
    }
</style>
""", unsafe_allow_html=True)

# Cấu hình trang
st.set_page_config(page_title="Đồ án Phân loại Cảm xúc", layout="wide")

st.title("Trợ lý Phân loại Cảm xúc Tiếng Việt")

# Dùng thẻ h4 để áp dụng CSS số 1 ở trên
st.markdown("#### Sử dụng PhoBERT (Transformer) & SQLite")


# --- LOAD MODEL (DÙNG CACHE) ---
@st.cache_resource
def load_engine():
    return SentimentEngine()


try:
    with st.spinner("Đang tải mô hình PhoBERT... Vui lòng đợi..."):
        engine = load_engine()
    db = SentimentDatabase()
except Exception as e:
    st.error(f"Lỗi khởi tạo: {e}. Vui lòng kiểm tra lại kết nối mạng và file nlp_engine.py.")
    st.stop()

# --- PHẦN 1: PHÂN TÍCH ---

st.subheader("Phân tích văn bản")
text_input = st.text_area("Nhập câu tiếng Việt:", height=150, placeholder="Ví dụ: Hôm nay tôi rất vui...")

# Nút Phân loại (Sẽ to lên nhờ CSS số 3)
if st.button("🔍 Phân loại ngay", type="primary", use_container_width=True):
    if not text_input.strip():
        st.warning("Vui lòng nhập nội dung!")
    else:
        with st.spinner("Đang phân tích..."):
            result = engine.classify(text_input)

        if "error" in result:
            st.error(result["error"])
        else:
            sentiment = result['sentiment']
            color = "green" if sentiment == "POSITIVE" else "red" if sentiment == "NEGATIVE" else "gray"

            st.divider()
            st.markdown(f"### Kết quả: <span style='color:{color}'>{sentiment}</span>", unsafe_allow_html=True)
            st.progress(result['score'])
            st.write(f"**Độ tin cậy:** {result['score']:.4f}")

            with st.expander("Xem chi tiết xử lý"):
                st.write(f"**Text gốc:** {result['text']}")
                st.write(f"**Clean text:** {result['clean_text']}")

            st.toast("Đã lưu vào lịch sử!", icon="💾")

# --- PHẦN 2: LỊCH SỬ ---

st.divider()
st.subheader("⏳ Lịch sử phân loại gần đây")

col_button1, col_button2 = st.columns(2)

with col_button1:
    # Nút Cập nhật (Sẽ to lên nhờ CSS số 3)
    if st.button("🔄 Cập nhật lịch sử", use_container_width=True):
        st.rerun()

with col_button2:
    if st.button("❌ Xóa Lịch sử", type="secondary", use_container_width=True, help="Xóa tất cả bản ghi lịch sử"):
        db.clear_history()
        st.toast("Đã xóa toàn bộ lịch sử thành công!", icon="🗑️")
        st.rerun()

history_data = db.get_history()

if history_data:
    df = pd.DataFrame(history_data, columns=["Nội dung", "Cảm xúc", "Score", "Thời gian"])
    html_table = df.to_html(index=False, border=0, justify="left")
    # Hiển thị bảng HTML
    st.markdown(html_table, unsafe_allow_html=True)
else:
    # Thông báo này (Sẽ to lên nhờ CSS số 4)
    st.info("Chưa có lịch sử phân loại nào.")