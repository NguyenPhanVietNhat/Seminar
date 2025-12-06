===================================================================
DO AN MON HOC: UNG DUNG PHAN LOAI CAM XUC TIENG VIET (PHOBERT)
===================================================================

TRANG THAI: HOAN THANH
CONG NGHE CHINH: Streamlit, PhoBERT (Transformer), SQLite

Ung dung nay su dung mo hinh Transformer (PhoBERT) de phan loai cam xuc (POSITIVE, NEGATIVE, NEUTRAL) cho van ban Tieng Viet.

-------------------------------------------------------------------
THONG TIN SINH VIEN
-------------------------------------------------------------------

Ho va ten: Nguyen Phan Viet Nhat
Ma so sinh vien: 3122410279
Giang vien huong dan: Nguyen Tuan Dang
-------------------------------------------------------------------
TINH NANG VA GIAI PHAP CHINH
-------------------------------------------------------------------

- Phan loai: Du doan 3 nhan cam xuc voi do chinh xac >= 65%.
- Logic Nguong: Ap dung nguong tin cay 0.8 de loc du doan.
- Toi uu Hieu nang: Su dung co che caching de tai mo hinh PhoBERT chi 1 lan duy nhat.
- Quan ly Du lieu: Tich hop SQLite de luu tru lich su phan loai.
- Tien xu ly: Thuc hien tach tu (Word Tokenization) Tieng Viet bang Underthesea.

-------------------------------------------------------------------
CONG NGHE SU DUNG (TECH STACK)
-------------------------------------------------------------------

- Mo hinh NLP: PhoBERT (Hugging Face Transformers)
- Giao dien Web: Streamlit
- Database: SQLite 3
- Tien xu ly: Underthesea
- Ngon ngu: Python 3.8+

-------------------------------------------------------------------
HUONG DAN CAI DAT VA KHOI CHAY
-------------------------------------------------------------------

Buoc 1: Cai dat Thu vien
Mo Terminal tai thu muc du an va chay lenh sau de cai dat toan bo thu vien tu requirements.txt:

pip install -r requirements.txt

Buoc 2: Khoi dong Ung dung
Chay mot trong hai cach sau:

1. Chay bang Script (Windows): Nhấn đúp chuột vao file start_app.bat
2. Chay bang Lenh: streamlit run app.py

-------------------------------------------------------------------
CAU TRUC DU AN CHINH
-------------------------------------------------------------------

- app.py: Giao dien Streamlit UI.
- nlp_engine.py: Logic chinh, chua PhoBERT Classifier.
- db.py: Quan ly ket noi va luu tru SQLite.
- preprocess.py: Xu ly tien xu ly (tach tu).
- requirements.txt: Danh sach thu vien can cai dat.
- start_app.bat: Script chay nhanh.

-------------------------------------------------------------------
-------------------------------------------------------------------