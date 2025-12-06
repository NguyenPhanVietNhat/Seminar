@echo off
REM Kích hoạt môi trường ảo (Virtual Environment)
call venv\Scripts\activate

REM Chạy ứng dụng Streamlit
echo Dang khoi dong ung dung. Vui long cho...
streamlit run app.py

REM Lệnh tạm dừng để cửa sổ không đóng ngay nếu có lỗi
pause