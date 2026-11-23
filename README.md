# Hotel Booking Demand – Phân tích hành vi đặt phòng và hủy phòng khách sạn

Đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu**, Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên – ĐHQG-HCM.
---

## 1. Thành viên nhóm

| STT | Họ và tên | MSSV | Vai trò chính | Sản phẩm đầu ra |
|---:|---|---|---|---|
| 1 | Nguyễn Trà My | [cần bổ sung] | Data Collection, Data Exploration, Question Formulation: Q1 & Q2 | `01_collection_exploration.ipynb`, `02_analysis_questions12.ipynb` |
| 2 | Võ Đăng Khoa | [cần bổ sung] | Data Preprocessing, Question Formulation: Q3 & Q4 | `02_analysis.ipynb`, `02_analysis_questions34.ipynb`, `src/preprocessing.py` |
| 3 | Trần Nhật Nam | [cần bổ sung] | Question Formulation: Q5 & Q6 (Machine Learning) | `02_analysis_question5.ipynb`, `03_ml_question.ipynb` |
| – | Cả nhóm | – | Summary & Reflection | `04_summary_reflection.ipynb` |

## 2. Phân công câu hỏi và công việc

Mỗi thành viên phụ trách 2 câu hỏi; câu hỏi Q6 được trả lời bằng mô hình Machine Learning.

| Câu hỏi | Người phụ trách | Loại | Notebook |
|---|---|---|---|
| Q1 | Nguyễn Trà My | Phân tích | `02_analysis_questions12.ipynb` |
| Q2 | Nguyễn Trà My | Phân tích | `02_analysis_questions12.ipynb` |
| Q3 | Võ Đăng Khoa | Phân tích | `02_analysis_questions34.ipynb` |
| Q4 | Võ Đăng Khoa | Phân tích | `02_analysis_questions34.ipynb` |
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

| Câu | Câu hỏi | Tiêu chí D1–D6 | Notebook | Trạng thái |
|---|---|---|---|---|
| Q1 | Giữa P1 (09/2015–08/2016) và P2 (09/2016–08/2017), ADR của booking đã lưu trú thay đổi bao nhiêu, và phần thay đổi còn lại khi chuẩn hóa cơ cấu loại phòng đặt × phân khúc × tháng đến là bao nhiêu? | D2, D4, D5, D6 | `02_analysis_questions12.ipynb` | Đã phân tích |
| Q2 | Chênh lệch tỷ lệ hủy được ghi nhận giữa booking PRT và Foreign đáng tin cậy đến đâu khi kiểm soát khách sạn, phân khúc, đặt cọc và lead time, đồng thời xét dòng trùng và sai lệch ghi nhận quốc gia? | D4, D5, D6 | `02_analysis_questions12.ipynb` | Đã phân tích |
| Q3 | Trong các booking còn hiệu lực ở đầu ngày D−7 (D = ngày đến dự kiến), bao nhiêu phần trăm bị hủy trong các ngày D−7…D hoặc No-Show, và tỷ lệ này khác nhau thế nào giữa hai khách sạn và các phân khúc khi đã chuẩn hóa theo lead time? | D2, D3, D4, D5, D6 | `02_analysis_questions34.ipynb` | Đã phân tích, đã chạy lại từ kernel sạch |
| Q4 | Với booking đã lưu trú, ADR của booking đặt trước 181–365 ngày chênh bao nhiêu phần trăm so với booking đặt trước 0–7 ngày khi so trong cùng khách sạn, năm-tháng đến, loại phòng đặt và phân khúc (trên các ô có cả hai nhóm, cùng trọng số ô)? | D3, D4, D5, D6 | `02_analysis_questions34.ipynb` | Đã phân tích, đã chạy lại từ kernel sạch |
| Q5 | Tỷ lệ hủy 99,4% của booking Non Refund có còn đứng vững khi đếm theo cụm booking suy ra và khi so với booking No Deposit trên cùng tập tầng khách sạn × phân khúc × lead time không? | D2, D3, D4, D5, D6 | `02_analysis_question5.ipynb` | Đã phân tích, đã chạy lại từ kernel sạch |
| Q6 (ML) | Tại thời điểm tạo booking, chỉ dùng thông tin có sẵn lúc đó, có dự đoán được booking sẽ bị hủy hoặc No-Show không, và tốt hơn mô hình cơ sở bao nhiêu? | – | `03_ml_question.ipynb` | **Chưa triển khai ML**: mới có câu hỏi và kế hoạch thực nghiệm, chưa huấn luyện mô hình, chưa có kết quả |

Các câu phân tích bao phủ 5/6 tiêu chí (D2–D6); D1 (kết hợp với bảng/bộ dữ liệu khác) chưa được dùng. Q3, Q4, Q5 dùng **cụm booking suy ra theo quy tắc** (`src/analysis_utils.py`, `CLUSTER_COLUMNS`: cùng khách sạn, ngày đến, lead time, agent, company, phân khúc, kênh, loại đặt cọc, loại khách; không dùng cột kết quả) làm đơn vị rút mẫu khi bootstrap khoảng tin cậy, vì các dòng giống hệt không độc lập. Cụm **không phải** lô hay đoàn đã được xác nhận (dữ liệu không có mã booking); độ nhạy với ba định nghĩa cụm rộng hơn, trong đó có định nghĩa bỏ `deposit_type`, được báo trong từng notebook.

## 5. Kết quả chính

### 5.1. Kết quả theo câu hỏi

- **Q1.** ADR trung bình theo booking đã lưu trú tăng 13,82% (City) và 11,69% (Resort) giữa P1 và P2; khi giữ cố định cơ cấu loại phòng đặt × phân khúc × tháng đến, mức tăng chuẩn hóa khoảng 10,6% và 9,6% (xem `02_analysis_questions12.ipynb`).
- **Q2.** Sau kiểm soát khách sạn, phân khúc, đặt cọc và lead time, OR Mantel–Haenszel của nhóm PRT so với Foreign là 4,91 (CI 95% 4,73–5,09), giảm còn 3,68 khi bỏ dòng trùng. Tỷ lệ hủy chuẩn hóa là 49,7% so với 24,8% (chênh 24,9 điểm %); OR không phải tỷ số xác suất. Độ lớn phụ thuộc vào phân khúc, dòng trùng và khả năng sai lệch ghi nhận quốc gia.
- **Q3.** Trong 61.762 booking còn hiệu lực ở đầu ngày D−7, 8,62% booking City Hotel và 4,51% booking Resort Hotel bị hủy trong các ngày D−7…D (8 ngày lịch) hoặc No-Show. Chênh lệch City − Resort sau chuẩn hóa theo phân khúc × lead time là 4,24 điểm % (CI 95% theo cụm 3,35–5,11). Trên cùng tập tầng khách sạn × lead time, Groups cao nhất (11,98%) và Offline TA/TO thấp nhất (5,68%) trong cả 9 phương án kiểm tra độ vững, kể cả hai quy ước biên khác cho ngày D−7 (City 7,61–8,74% tùy quy ước).
- **Q4.** Trên các ô khách sạn × năm-tháng đến × loại phòng đặt × phân khúc có cả hai nhóm, với cùng trọng số ô, booking đặt trước 181–365 ngày có ADR thấp hơn booking đặt trước 0–7 ngày **17,59% ở City (CI 95% theo cụm 15,42–19,23%)** và **15,08% ở Resort (CI 12,91–17,10%)**; các ô này chứa khoảng 57–58% booking 0–7 ngày. Chênh lệch tập trung ở Online TA và Direct. So sánh thô bị mùa vụ làm nhiễu: ở Resort, nếu chỉ cân bằng khách sạn thì đặt sớm lại đắt hơn 17,66%. *Bản trước (23/11/2026, phiên 1) báo −11,61% và −5,92% bằng một phương pháp không so hai nhóm trong cùng điều kiện; kết quả đó đã được thay thế (xem notebook, mục Q4.4).*
- **Q5.** 14.587 booking Non Refund chỉ thuộc 781 cụm suy ra; 92,7% lượt hủy Non Refund thuộc các cụm bị hủy toàn bộ trong cùng một ngày. So với booking No Deposit có cùng cơ cấu khách sạn × phân khúc × lead time (cùng tập tầng), chênh lệch tỷ lệ hủy là 71,8 điểm % theo dòng (CI 68,4–74,7) và 70,15 điểm % theo cụm; thấp nhất 39,0 điểm % khi thêm mã quốc gia vào tầng. Trong 28 cụm chứa cả hai loại đặt cọc (khi bỏ `deposit_type` khỏi định nghĩa cụm), chênh lệch trong cùng cụm chỉ còn 34,1 điểm % (CI 16,8–51,1).
- **Q6.** Chưa có kết quả: mô hình chưa được huấn luyện.

### 5.2. Phát hiện từ bước khám phá dữ liệu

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
├── src/                     # hàm dùng lại: preprocessing.py (tiền xử lý), analysis_utils.py (phân tích Q1–Q5)
├── tests/                   # kiểm thử cho src/ (pytest)
├── notebooks/
│   ├── 01_collection_exploration.ipynb   # thu thập và khám phá dữ liệu
│   ├── 02_analysis.ipynb                 # tiền xử lý dùng chung; còn phần phân tích mang số câu cũ
│   ├── 02_analysis_questions34.ipynb     # Q3, Q4: thời điểm hủy và ADR theo lead time – Võ Đăng Khoa
│   ├── 02_analysis_questions12.ipynb     # Q1, Q2: ADR giữa hai giai đoạn và quốc gia – Nguyễn Trà My
│   ├── 02_analysis_question5.ipynb       # câu hỏi Q5
│   ├── 03_ml_question.ipynb              # câu hỏi Q6 (Machine Learning) – hiện mới có kế hoạch thực nghiệm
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
2. `notebooks/02_analysis.ipynb` – chạy phần tiền xử lý để tạo `data/processed/` trước các notebook câu hỏi. Phần phân tích B, C trong file này còn dùng số câu cũ; danh sách câu hỏi và phân công hiện tại theo hai notebook `questions12`, `questions34` bên dưới.
3. `notebooks/02_analysis_questions12.ipynb` (Q1, Q2 – Nguyễn Trà My), `notebooks/02_analysis_questions34.ipynb` (Q3, Q4 – Võ Đăng Khoa), `notebooks/02_analysis_question5.ipynb` (Q5 – Trần Nhật Nam).
4. `notebooks/03_ml_question.ipynb` – câu hỏi Q6 (Machine Learning). Hiện notebook chỉ gồm kế hoạch thực nghiệm (Markdown), chưa có code để chạy.
5. `notebooks/04_summary_reflection.ipynb` – tổng kết kết quả và phản ánh cá nhân.

```bash
jupyter notebook
python -m pytest tests -q    # (tùy chọn) kiểm thử các hàm trong src/
```

## 8. Sử dụng công cụ LLM

Các lần sử dụng công cụ LLM được ghi lại trong [`LLM_USAGE.md`](LLM_USAGE.md), gồm công cụ đã dùng, nội dung đã hỏi và cách nhóm sử dụng hoặc chỉnh sửa câu trả lời.
