# Nhật ký sử dụng công cụ LLM (`LLM_USAGE.md`)

Tài liệu ghi nhận các lần sử dụng công cụ LLM trong quá trình thực hiện đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu**, theo quy định liêm chính học thuật (chỉ dùng như trợ lý giải thích khái niệm, hàm thư viện, sửa lỗi và cấu trúc quy trình; không dùng viết hộ phần phân tích hay tự đánh giá cá nhân).

---

## Trần Nhật Nam 

| Hạng mục | Nội dung |
|---|---|
| **Công cụ** | Antigravity (Gemini) |
| **Đã hỏi / nhờ hỗ trợ** | - Tóm tắt yêu cầu đề bài (`CSC17104_2026_Final_Project.pdf`) và đối chiếu với chỉ dẫn của leader và cấu trúc repo hiện tại.<br>- Giải thích vai trò file `data/raw/hotel_bookings.csv` và `data/processed/hotel_bookings_processed.csv`.<br>- Rà sửa các tham chiếu kế hoạch cũ trong `03_ml_question.ipynb` (gỡ tên file/hàm không còn trong repo, chỉnh lại số thứ tự Q1–Q4 cho khớp `02_analysis.ipynb`).<br>- Hướng dẫn cách xây dựng `ColumnTransformer` + `Pipeline` (`SimpleImputer`, `StandardScaler`, `OneHotEncoder` gộp mức hiếm với `min_frequency`), cách tạo Time-based CV mở rộng theo tháng đến và cách chọn ngưỡng trên Validation.<br>- Chẩn đoán và khắc phục tình trạng chạy chậm/kẹt CPU do lồng `n_jobs=-1` trong `RandomForestClassifier` và `GridSearchCV`.<br>- Hướng dẫn cấu trúc code đánh giá Test 1 lần, kiểm tra độ nhạy bỏ trùng / trọng số cụm / booking mới, vẽ biểu đồ Confusion Matrix, Precision–Recall, Calibration, tính `permutation_importance` và lập cấu trúc các ý cần có cho phần trả lời Q6. |
| **Cách sử dụng, kiểm chứng & chỉnh sửa** | - Cài đặt môi trường Conda trên WSL và chạy mục 0–2.3 của `02_analysis.ipynb` để tạo dữ liệu processed.<br>- Kiểm tra và chỉnh sửa các ô code/Markdown, đổi `n_jobs=1` trong `RandomForestClassifier` và thêm `verbose=1`, rồi tự chạy lại toàn bộ notebook từ kernel sạch (`[1]` đến `[13]`) và kiểm tra mọi `assert` đạt.<br>- Tự điền phần phân tích, diễn giải và trả lời Q6 ở mục 9.1, tự đối chiếu từng con số với output thực tế. |

