# Nhật ký sử dụng công cụ LLM (`LLM_USAGE.md`)

Tài liệu ghi nhận các lần sử dụng công cụ LLM trong quá trình thực hiện đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu**, theo quy định liêm chính học thuật (chỉ dùng như trợ lý giải thích khái niệm, hàm thư viện, sửa lỗi và cấu trúc quy trình; không dùng viết hộ phần phân tích hay tự đánh giá cá nhân).

---

## Trần Nhật Nam 

| Hạng mục | Nội dung |
|---|---|
| **Công cụ** | Antigravity (Gemini) |
| **Đã hỏi / nhờ hỗ trợ** | - Tóm tắt yêu cầu đề bài (`CSC17104_2026_Final_Project.pdf`) và đối chiếu với chỉ dẫn của leader và cấu trúc repo hiện tại.<br>- Giải thích vai trò file `data/raw/hotel_bookings.csv` và `data/processed/hotel_bookings_processed.csv`.<br>- Rà sửa các tham chiếu kế hoạch cũ trong `03_ml_question.ipynb` (gỡ tên file/hàm không còn trong repo, chỉnh lại số thứ tự Q1–Q4 cho khớp `02_analysis.ipynb`).<br>- Hướng dẫn cách xây dựng `ColumnTransformer` + `Pipeline` (`SimpleImputer`, `StandardScaler`, `OneHotEncoder` gộp mức hiếm với `min_frequency`) và chọn ngưỡng trên Validation.<br>- Chẩn đoán và khắc phục tình trạng chạy chậm/kẹt CPU do lồng `n_jobs=-1` trong `RandomForestClassifier` và `GridSearchCV`.<br>- Rà soát lỗi lệch trục thời gian ở phiên bản chia theo `arrival_date` ban đầu, thiết kế lại cách chia Train/Validation/Test và 4-fold CV theo lịch triển khai nhân quả (`expected_checkout < T` và `booking_date >= T`), bổ sung phân tầng rủi ro snapshot cho Bộ A cùng các phép kiểm tra độ nhạy (`booking_changes == 0`, Bộ A bỏ `previous_*`, refit trước `T_test`).<br>- Chuẩn hóa thuật ngữ Average Precision (AP), thêm mốc tham chiếu `DummyClassifier(always_cancel)`, bổ sung tỷ lệ hủy trong bảng robustness, số ca hủy/dự đoán hủy trong phân tích lỗi, kiểm tra tương quan biến cho Permutation Importance và thang log-odds cho hệ số Logistic Regression. |
| **Cách sử dụng, kiểm chứng & chỉnh sửa** | - Cài đặt môi trường Conda trên WSL và chạy mục 0–2.3 của `02_analysis.ipynb` để tạo dữ liệu processed.<br>- Kiểm tra và chỉnh sửa các ô code/Markdown, đổi `n_jobs=1` trong `RandomForestClassifier`, tự kiểm chứng các điều kiện thời gian (`rsd >= booking_date`, `rsd <= expected_checkout`, `0` chồng lấn cụm) và chạy lại toàn bộ notebook từ kernel sạch (`[1]` đến `[13]`) để xác nhận mọi `assert` đạt và biểu đồ hiển thị rõ.<br>- Đọc, kiểm tra và đối chiếu từng con số ở mục 9.1, `02_analysis.ipynb` (mục 4.1–4.3) và `README.md` với output thực tế sau lần chạy lại. |

