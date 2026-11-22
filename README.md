# Hotel Booking Demand – Phân tích hành vi đặt phòng và hủy phòng khách sạn

Đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu**, Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên – ĐHQG-HCM.
---

## 1. Thành viên nhóm

| STT | Họ và tên | MSSV | Vai trò chính | Sản phẩm đầu ra |
|---:|---|---|---|---|
| 1 | Nguyễn Trà My | [cần bổ sung] | Data Collection, Data Exploration, Question Formulation: Q1 & Q2 | `01_collection_exploration.ipynb`, `02_analysis_questions12.ipynb` |
| 2 | Võ Đăng Khoa | [cần bổ sung] | Data Preprocessing, Question Formulation: Q3 & Q4 | `02_analysis.ipynb`, `src/preprocessing.py` |
| 3 | Trần Nhật Nam | [cần bổ sung] | Question Formulation: Q5 & Q6 (Machine Learning) | `02_analysis_question5.ipynb`, `03_ml_question.ipynb` |
| – | Cả nhóm | – | Summary & Reflection | `04_summary_reflection.ipynb` |

## 2. Phân công câu hỏi và công việc

Mỗi thành viên phụ trách 2 câu hỏi; câu hỏi Q6 được trả lời bằng mô hình Machine Learning.

| Câu hỏi | Người phụ trách | Loại | Notebook |
|---|---|---|---|
| Q1 | Nguyễn Trà My | Phân tích | `02_analysis_questions12.ipynb` |
| Q2 | Nguyễn Trà My | Phân tích | `02_analysis_questions12.ipynb` |
| Q3 | Võ Đăng Khoa | Phân tích | `02_analysis.ipynb` |
| Q4 | Võ Đăng Khoa | Phân tích | `02_analysis.ipynb` |
| Q5 | Trần Nhật Nam | Phân tích | `02_analysis_question5.ipynb` |
| Q6 | Trần Nhật Nam | Machine Learning | `03_ml_question.ipynb` |

**Công việc chung của cả nhóm:** tổng kết và phản ánh (`04_summary_reflection.ipynb`, mỗi thành viên viết phần phản ánh cá nhân của mình), README, `environment.yml`, `LLM_USAGE.md` và slide thuyết trình.

## 3. Bộ dữ liệu

### 3.1. Mô tả

Bộ dữ liệu **Hotel Booking Demand** ghi lại các lượt đặt phòng tại hai khách sạn ở Bồ Đào Nha: một khách sạn nghỉ dưỡng (Resort Hotel) ở Algarve và một khách sạn thành phố (City Hotel) ở Lisbon. Dữ liệu gồm cả các lượt khách đã đến ở, các lượt bị hủy và các trường hợp khách không đến (No-Show).

- **Quy mô:** 119.390 dòng × 32 cột. Mỗi dòng là một lượt đặt phòng, không phải một khách hàng.
- **Thời gian:** ngày đến dự kiến từ 01/07/2015 đến 31/08/2017.
- **Nội dung chính:** loại khách sạn, kết quả đặt phòng (`is_canceled`), thời gian đặt trước, ngày đến, số đêm lưu trú, số khách, loại bữa ăn, quốc gia, phân khúc thị trường, kênh phân phối, loại phòng, loại đặt cọc, đại lý, công ty, giá phòng trung bình mỗi đêm (`adr`), các yêu cầu đặc biệt và trạng thái cuối của booking.
- **Phương pháp thu thập:** trích xuất từ hệ thống quản lý khách sạn (Property Management System), tức dữ liệu từ hồ sơ hành chính. Thông tin định danh khách hàng đã được loại bỏ.

### 3.2. Nguồn và giấy phép

- **Nền tảng:** Kaggle – https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- **Tác giả gốc:** Nuno Antonio, Ana de Almeida và Luis Nunes.
- **Bài báo gốc:** Antonio, N., de Almeida, A., & Nunes, L. (2019). *Hotel booking demand datasets*. Data in Brief, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- **Giấy phép:** Creative Commons Attribution 4.0 International (CC BY 4.0). Khi sử dụng cần ghi nhận tác giả gốc, dẫn nguồn và ghi rõ nếu dữ liệu đã được chỉnh sửa.

### 3.3. Các notebook công khai liên quan

Bộ dữ liệu này đã có nhiều notebook phân tích công khai trên Kaggle. Nhóm liệt kê các notebook đã tham khảo và nêu điểm khác biệt của câu hỏi của nhóm.

| Notebook | Tác giả | Nội dung chính | Điểm khác biệt của nhóm |
|---|---|---|---|
| [cần bổ sung] | [cần bổ sung] | [cần bổ sung] | [cần bổ sung] |

## 4. Danh sách câu hỏi

`[cần bổ sung]` – Nhóm sẽ chốt 6 câu hỏi chính thức (Q1–Q6) theo phân công ở mục 2. Một số hướng đang được cân nhắc từ bước khám phá dữ liệu:

- Xu hướng "đặt càng sớm càng dễ hủy" có khác nhau giữa hai khách sạn và giữa các phân khúc thị trường không?
- Nhóm booking đặt cọc Non Refund có đặc điểm gì về phân khúc, đại lý, quốc gia và thời gian đặt trước?
- Số booking và giá phòng thay đổi theo tháng như thế nào ở mỗi khách sạn, khi so sánh cùng kỳ giữa các năm?
- Khách Bồ Đào Nha hủy nhiều hơn khách nước ngoài; khác biệt này có còn khi xét cùng kênh đặt phòng hoặc cùng thời gian đặt trước không?
- **(Machine Learning)** Dự đoán một booking có bị hủy hay không ngay tại thời điểm đặt phòng, sau khi loại các cột gây rò rỉ dữ liệu.

## 5. Kết quả chính

`[cần bổ sung]` – Phần này sẽ được cập nhật sau khi trả lời các câu hỏi. Dưới đây là một số phát hiện sơ bộ từ bước khám phá dữ liệu:

- City Hotel chiếm khoảng 66% số booking và có tỷ lệ hủy cao hơn Resort Hotel (41,7% so với 27,8%). Tỷ lệ hủy tính cả Canceled và No-Show.
- Booking được đặt càng sớm thì tỷ lệ hủy càng cao, ở cả hai khách sạn.
- Booking đặt cọc Non Refund có tỷ lệ hủy khoảng 99,4%. Đây là kết quả bất ngờ nhất và cần kiểm tra thêm thời điểm ghi nhận `deposit_type`.
- Dữ liệu có 31.994 dòng trùng (26,8%) nhưng không có mã booking để xác minh, nên nhóm giữ nguyên các dòng này.
- `reservation_status` và `reservation_status_date` chứa thông tin kết quả của booking, nên không được dùng làm đầu vào cho mô hình dự đoán hủy.

## 6. Cấu trúc thư mục

```
Hotel_Booking_Demand_LTKHDL/
├── README.md
├── environment.yml
├── LLM_USAGE.md
├── data/
│   ├── raw/                 # dữ liệu gốc (không đưa lên Git)
│   └── processed/           # dữ liệu sau xử lý (không đưa lên Git)
├── src/                     # các hàm Python dùng lại (preprocessing.py dùng trong 02_analysis.ipynb)
├── tests/                   # kiểm thử cho src/ (pytest)
├── notebooks/
│   ├── 01_collection_exploration.ipynb   # thu thập và khám phá dữ liệu
│   ├── 02_analysis.ipynb                 # tiền xử lý dữ liệu dùng chung + câu hỏi Q3, Q4
│   ├── 02_analysis_questions12.ipynb     # câu hỏi Q1, Q2
│   ├── 02_analysis_question5.ipynb       # câu hỏi Q5
│   ├── 03_ml_question.ipynb              # câu hỏi Q6 (Machine Learning)
│   └── 04_summary_reflection.ipynb       # tổng kết và phản ánh cá nhân
└── slides.pdf               # [cần bổ sung]
```

## 7. Cách chạy project

### 7.1. Tạo môi trường

```bash
conda env create -f environment.yml
conda activate hotel-booking-demand
```

### 7.2. Tải dữ liệu

File dữ liệu không được đưa lên Git. Tải file `hotel_bookings.csv` theo một trong hai cách sau và đặt vào thư mục `data/raw/`:

- **Cách 1:** tải thủ công từ trang Kaggle ở mục 3.2, giải nén và chép file `hotel_bookings.csv` vào `data/raw/`.
- **Cách 2:** dùng Kaggle API (cần cấu hình `kaggle.json` trước):

```bash
kaggle datasets download -d jessemostipak/hotel-booking-demand -p data/raw --unzip
```

Sau khi tải, đường dẫn file phải là `data/raw/hotel_bookings.csv`.

### 7.3. Chạy các notebook

Mở Jupyter từ thư mục gốc của project và chạy lần lượt theo thứ tự (Restart & Run All cho từng notebook):

1. `notebooks/01_collection_exploration.ipynb` – thu thập và khám phá dữ liệu.
2. `notebooks/02_analysis.ipynb` – tiền xử lý dữ liệu (tạo các file trong `data/processed/`) và câu hỏi Q3, Q4; cần chạy trước các notebook phân tích khác. Notebook dùng module `src/preprocessing.py`, nên phải chạy trong thư mục project (từ thư mục gốc hoặc `notebooks/`).
3. `notebooks/02_analysis_questions12.ipynb`, `02_analysis_question5.ipynb` – trả lời các câu hỏi Q1, Q2, Q5.
4. `notebooks/03_ml_question.ipynb` – câu hỏi Q6 (Machine Learning).
5. `notebooks/04_summary_reflection.ipynb` – tổng kết kết quả và phản ánh cá nhân.

```bash
jupyter notebook
python -m pytest tests -q    # (tùy chọn) kiểm thử các hàm trong src/
```

## 8. Sử dụng công cụ LLM

Các lần sử dụng công cụ LLM được ghi lại trong [`LLM_USAGE.md`](LLM_USAGE.md), gồm công cụ đã dùng, nội dung đã hỏi và cách nhóm sử dụng hoặc chỉnh sửa câu trả lời.
