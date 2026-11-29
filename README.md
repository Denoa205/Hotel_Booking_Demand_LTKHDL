# Hotel Booking Demand – Phân tích hành vi đặt phòng và hủy phòng khách sạn

Đồ án cuối kỳ môn **CSC17104 – Lập trình cho Khoa học Dữ liệu**, Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên – ĐHQG-HCM.
---

## 1. Thành viên nhóm

| STT | Họ và tên | MSSV | Vai trò chính | Sản phẩm đầu ra |
|---:|---|---|---|---|
| 1 | Nguyễn Trà My | [cần bổ sung] | Data Collection, Data Exploration, Question Formulation: Q1 & Q2 | `01_collection_exploration.ipynb`, `02_analysis.ipynb` (Q1, Q2) |
| 2 | Võ Đăng Khoa | [cần bổ sung] | Data Preprocessing, Question Formulation: Q3 & Q4 | `02_analysis.ipynb` (tiền xử lý chung, Q3, Q4) |
| 3 | Trần Nhật Nam | 24120387 | Question Formulation: Q5 & Q6 (Machine Learning) | `02_analysis.ipynb` (Q5), `03_ml_question.ipynb` |
| – | Cả nhóm | – | Summary & Reflection | `02_analysis.ipynb` (mục 4; phản ánh cá nhân ở mục 4.3) |

## 2. Phân công câu hỏi và công việc

Mỗi thành viên phụ trách 2 câu hỏi; Q6 được trả lời bằng mô hình Machine Learning.

| Câu hỏi | Người phụ trách | Loại | Notebook |
|---|---|---|---|
| Q1 | Nguyễn Trà My | Phân tích | `02_analysis.ipynb` |
| Q2 | Nguyễn Trà My | Phân tích | `02_analysis.ipynb` |
| Q3 | Võ Đăng Khoa | Phân tích | `02_analysis.ipynb` |
| Q4 | Võ Đăng Khoa | Phân tích | `02_analysis.ipynb` |
| Q5 | Trần Nhật Nam | Phân tích | `02_analysis.ipynb` |
| Q6 | Trần Nhật Nam | Machine Learning | `03_ml_question.ipynb` |

> **Trạng thái (26/11/2026):** Q1–Q5 đã có trong `02_analysis.ipynb`, và Q6 đã được triển khai, kiểm định và cập nhật theo lịch triển khai nhân quả trong `03_ml_question.ipynb`. Các hàm hỗ trợ được import từ `src/`. Phần phản ánh cá nhân ở mục 4.3 của `02_analysis.ipynb` chưa hoàn thiện cho tất cả thành viên. Danh sách việc cần hoàn thành ở mục 9.

**Công việc chung của cả nhóm:** tổng kết tại mục 4 của `02_analysis.ipynb` (mỗi thành viên tự viết phần phản ánh ở mục 4.3), README, `environment.yml`, `LLM_USAGE.md` và slide thuyết trình.

## 3. Bộ dữ liệu

### 3.1. Mô tả

Bộ dữ liệu **Hotel Booking Demand** ghi lại các lượt đặt phòng tại hai khách sạn ở Bồ Đào Nha: một khách sạn nghỉ dưỡng (Resort Hotel) ở Algarve và một khách sạn thành phố (City Hotel) ở Lisbon. Dữ liệu gồm cả các lượt khách đã đến ở, các lượt bị hủy và các trường hợp khách không đến (No-Show).

- **Quy mô:** 119.390 dòng × 32 cột. Mỗi dòng là một lượt đặt phòng, không phải một khách hàng.
- **Kiểm chứng tệp raw:** `data/raw/hotel_bookings.csv`, UTF-8 không BOM; `reservation_status_date` có dạng `YYYY-MM-DD`. SHA-256: `7c2ae42a7353905ea136e5c2287f17c92c5435826598bfbb8491c6f0c7b1fc06` (đối chiếu ngày 29/11/2026).
- **Thời gian:** ngày đến dự kiến từ 01/07/2015 đến 31/08/2017.
- **Nội dung chính:** loại khách sạn, kết quả đặt phòng (`is_canceled`), thời gian đặt trước, ngày đến, số đêm lưu trú, số khách, loại bữa ăn, quốc gia, phân khúc thị trường, kênh phân phối, loại phòng, loại đặt cọc, đại lý, công ty, giá phòng trung bình mỗi đêm (`adr`), các yêu cầu đặc biệt và trạng thái cuối của booking.
- **Phương pháp thu thập:** trích xuất từ hệ thống quản lý khách sạn (Property Management System), tức dữ liệu từ hồ sơ hành chính. Thông tin định danh khách hàng đã được loại bỏ.

### 3.2. Nguồn và giấy phép

- **Nguồn tải:** [Hotel Booking Demand trên Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand).
- **Người đăng trên Kaggle:** Jesse Mostipak; phân biệt với các tác giả công bố dữ liệu gốc bên dưới.
- **Tác giả gốc:** Nuno Antonio, Ana de Almeida và Luis Nunes.
- **Bài báo gốc:** Antonio, N., de Almeida, A., & Nunes, L. (2019). *Hotel booking demand datasets*. Data in Brief, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- **Giấy phép dữ liệu gốc:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), được ghi trong [bài công bố gốc](https://pmc.ncbi.nlm.nih.gov/articles/PMC6297060/). Cần ghi nhận tác giả, dẫn nguồn và nêu các chỉnh sửa. Metadata giấy phép của bản Kaggle chưa đọc lại được trong lần rà soát này; không suy giấy phép từ notebook hoặc bản dữ liệu khác.

### 3.3. Các công trình liên quan (Related Work)

Hotel Booking Demand đã có nhiều phân tích về ADR, mùa vụ và hủy phòng. Nhóm đối chiếu tám công trình với notebook hiện tại để nêu phần trùng và phần bổ sung, không coi các chủ đề này là hoàn toàn mới.

**Phạm vi xác minh (24/11/2026):** đọc toàn văn ba bài báo và code năm notebook, gồm một nguồn Kaggle được đối chiếu qua GitHub cùng tác giả. Không chạy lại code bên ngoài. Các bản code GitHub được cố định phiên bản; dùng liên kết raw khi giao diện notebook không hiển thị.

| Công trình | Nội dung/phương pháp chính | Câu hỏi liên quan | Điểm khác biệt của nhóm |
|---|---|---|---|
| Antonio, de Almeida & Nunes (2019), [Hotel booking demand datasets](https://doi.org/10.1016/j.dib.2018.11.126) — bài giới thiệu dữ liệu; [toàn văn](https://pmc.ncbi.nlm.nih.gov/articles/PMC6297060/) | Công bố dữ liệu H1–H2, định nghĩa biến, thống kê và mốc trích xuất PMS. | Q1–Q6 | Nguồn dữ liệu gốc; không phải notebook trả lời các câu hỏi của nhóm. |
| Song (2021), [Simultaneous statistical modelling of excess zeros, over/underdispersion, and multimodality with applications in hotel industry](https://doi.org/10.1080/02664763.2020.1769577) — bài báo; [toàn văn](https://pmc.ncbi.nlm.nih.gov/articles/PMC9042022/) | Dùng H1–H2 của Antonio và cộng sự. Mô hình Hermite tổng quát có thành phần tăng xác suất tại 0; phân tích thời gian hủy trong 30 ngày trước ngày đến, với LOS và log(ADR). | Q1 | Đã nghiên cứu đúng biến thời gian hủy. Q1 so tỷ trọng hủy sát ngày theo khách sạn/phân khúc, kiểm soát lead time, có CI và ngưỡng 3/7/14; không xây mô hình Hermite. |
| `alfredkondoro`, [EDA - Hotel Booking Demand](https://www.kaggle.com/code/alfredkondoro/eda-hotel-booking-demand) — Kaggle; [code GitHub cùng tác giả](https://raw.githubusercontent.com/alfredkondoro/Exploratory_Data_Analysis-Hotel_Booking_Project/471289c120d7eb642a85d88aa4e88f840944b6f7/hotel-booking-project-exploratory-data-analysis.ipynb) | Làm sạch cùng CSV Kaggle: điền thiếu, bỏ trùng, tạo ngày đến/số đêm và heatmap tương quan; loại ADR, đặt cọc khỏi bảng cuối. | Q2, Q4, Q5 (tiền xử lý) | Nhóm giữ các cột cần cho từng câu hỏi; Q4 loại country thiếu thay vì điền mode. Khác biệt ở quy tắc xử lý và mục tiêu phân tích. |
| Ajit Sharad Mane (`ajitmane36`), [Hotel Booking Analysis](https://github.com/ajitmane36/EDA-Hotel-Booking-Analysis/blob/a54f7a2d8675e04532089af7e82d0762ff7dafed/Hotel_Booking_Analysis_Capstone_Project.ipynb) — GitHub; [raw](https://raw.githubusercontent.com/ajitmane36/EDA-Hotel-Booking-Analysis/a54f7a2d8675e04532089af7e82d0762ff7dafed/Hotel_Booking_Analysis_Capstone_Project.ipynb) | EDA hủy theo lead time/kênh/phân khúc, ADR theo phòng được giao, số booking theo quốc gia; bỏ trùng và chặn ngoại lệ bằng IQR. | Q1, Q2, Q4 | Q1 đo ngày hủy đến ngày đến; Q2 dùng phòng đặt và cùng tháng-năm; Q4 so tỷ lệ hủy PRT–khác, khác đếm booking theo quốc gia. |
| `alwin-saji-as`, [Hotel Booking Demand Analysis](https://github.com/alwin-saji-as/Hotel-Demand-Dataset-Analysis/blob/8dc9c69bee343bd839aad19cbc000fe95d87d76d/Notebook/Hotel_booking_analysis.ipynb) — GitHub; [raw](https://raw.githubusercontent.com/alwin-saji-as/Hotel-Demand-Dataset-Analysis/8dc9c69bee343bd839aad19cbc000fe95d87d76d/Notebook/Hotel_booking_analysis.ipynb) | ADR theo khách sạn × mùa; tỷ lệ hủy theo khách sạn × đặt cọc sau khi bỏ trùng. Đã ghi nhận Non Refund hủy cao. | Q2, Q3, Q5 | Nhóm so các nhóm lead time/giai đoạn cụ thể và kiểm tra giữ/bỏ trùng; hiện tượng Non Refund hủy cao đã có tiền lệ. |
| Rand Majed Salem (`Randsalem19`), [Hotel Booking Demand: Exploratory Analysis, Hypothesis Testing, and ML Preparation](https://github.com/Randsalem19/hotel-booking-demand-analysis/blob/d0e8ba5d6eb5b029f2ce898c636c3f452329039f/hotel-booking-demand-analysis/notebooks/Hotel_Booking_Demand_EDA.ipynb) — GitHub; [raw](https://raw.githubusercontent.com/Randsalem19/hotel-booking-demand-analysis/d0e8ba5d6eb5b029f2ce898c636c3f452329039f/hotel-booking-demand-analysis/notebooks/Hotel_Booking_Demand_EDA.ipynb) | Welch t-test/CI cho lead time, chi-square/Cramér's V cho đặt cọc–hủy; giữ trùng; Pipeline Logistic Regression, loại cột trạng thái kết quả. | Q1, Q5, Q6 | Đã có CI và kiểm soát rò rỉ. Nhóm Q1/Q5 đo chênh lệch trong cùng ô điều kiện, dùng bootstrap theo cụm và kiểm tra độ vững. |
| `Vishwa0611`, [Hotel Booking Cancellations — Project Overview](https://github.com/Vishwa0611/Hotel-Booking-Analysis/blob/b6b28d14b1b674593a0107f1fe496b21239255c2/analysis%20and%20cleaning.ipynb) — GitHub; [raw](https://raw.githubusercontent.com/Vishwa0611/Hotel-Booking-Analysis/b6b28d14b1b674593a0107f1fe496b21239255c2/analysis%20and%20cleaning.ipynb) | EDA lead time, đặt cọc, hủy theo tháng đến; code Logistic Regression/Random Forest, chia ngẫu nhiên phân tầng 80/20. | Q1, Q5, Q6 | Q1 xét hủy sát ngày, Q5 so trong cùng ô. Q6 dùng cùng họ mô hình (`LogisticRegression`, `RandomForestClassifier`), thêm baseline `DummyClassifier`, chia Train/Val/Test theo thời gian và phân tích lỗi. |
| Yang & Miao (2024), [Predicting hotel booking cancellations using tree-based neural network](https://doi.org/10.7717/peerj-cs.2473) — bài báo; [toàn văn PDF](https://pdfs.semanticscholar.org/27f8/db8c4e588733206d747538cee2964ed0046d.pdf) | TNN kết hợp cây/mạng nơ-ron trên H1–H2; train/test theo thời gian 75/25, time-series CV; loại country vì rò rỉ. | Q4, Q6 | Chia theo thời gian và rò rỉ từ quốc gia đã được xét. Q4 phân tích liên hệ PRT–hủy; Q6 dùng `LogisticRegression` và `RandomForestClassifier` trên hai bộ đặc trưng (không/có `deposit_type`, `country`), không xây TNN. |

**Phạm vi bổ sung theo Q1–Q6**

| Câu | Phạm vi và cách kiểm chứng của nhóm |
|---|---|
| Q1 | Song đã nghiên cứu thời gian hủy. Nhóm xét mọi booking Canceled cho tỷ lệ chung; so có kiểm soát trên lead time ≥ 15 ngày, theo khách sạn/phân khúc, CI và ngưỡng 3/7/14. |
| Q2 | Chỉ Check-Out có ADR dương; so 181–365 với 0–7 ngày trong cùng khách sạn × tháng-năm × phòng đặt, có CI và kiểm tra giữ ADR = 0. |
| Q3 | So 09/2015–08/2016 với 09/2016–08/2017 trong cùng tháng × phòng đặt, có CI cho kết quả chính và phương án bỏ trùng (D6), kiểm tra thêm khi giữ cố định phân khúc (D4). |
| Q4 | So tỷ lệ hủy PRT–khác trong cùng khách sạn × phân khúc; có CI 95% cho cả phân tích chính, bỏ các lần xuất hiện trùng sau dòng đầu tiên và chỉ xét No Deposit; không kết luận nhân quả về quốc tịch. |
| Q5 | Làm rõ hiện tượng Non Refund đã biết bằng so trong cùng khách sạn × phân khúc × lead time; có CI chính, bao phủ và đối chiếu cùng ô/trọng số khi bỏ trùng. |
| Q6 | Triển khai `DummyClassifier` (`most_frequent`, `always_cancel`, `prior`), `LogisticRegression` và `RandomForestClassifier` trong `Pipeline`; chia Train/Val/Test và 4-fold CV theo lịch triển khai nhân quả (`T_val = 2016-07-01`, `T_test = 2017-01-01`), chọn ngưỡng trên Val, kiểm tra độ nhạy snapshot/dòng trùng và phân tích lỗi. |

Q1 không phải nghiên cứu đầu tiên về thời điểm hủy; mẫu hình Non Refund của Q5 cũng đã được ghi nhận. Các so sánh là liên hệ quan sát. CI theo cụm chỉ phản ánh bất định theo giả định trong notebook; không khắc phục mọi phụ thuộc giữa booking hoặc mọi yếu tố gây nhiễu.

**Giới hạn xác minh:** nội dung Alfred dựa trên bản GitHub cùng tác giả; chưa xác nhận đồng nhất với phiên bản Kaggle hiện tại. Các notebook Kaggle gợi ý khác chưa đọc được code đầy đủ nên không dùng để so sánh kỹ thuật.

**Tài liệu tham khảo học thuật**

- Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief, 22*, 41–49. [DOI: 10.1016/j.dib.2018.11.126](https://doi.org/10.1016/j.dib.2018.11.126).
- Song, K.-S. (2021). Simultaneous statistical modelling of excess zeros, over/underdispersion, and multimodality with applications in hotel industry. *Journal of Applied Statistics, 48*(9), 1603–1627. [DOI: 10.1080/02664763.2020.1769577](https://doi.org/10.1080/02664763.2020.1769577).
- Yang, D., & Miao, X. (2024). Predicting hotel booking cancellations using tree-based neural network. *PeerJ Computer Science, 10*, e2473. [DOI: 10.7717/peerj-cs.2473](https://doi.org/10.7717/peerj-cs.2473).

Tác giả/tài khoản, nền tảng và URL notebook được ghi trong bảng; không gán năm phát hành chưa xác minh.

## 4. Danh sách câu hỏi

Số câu theo `notebooks/02_analysis.ipynb`.

| Câu | Câu hỏi | Tiêu chí D1–D6 | Notebook | Trạng thái |
|---|---|---|---|---|
| Q1 | Trong các booking `Canceled`, bao nhiêu phần trăm bị hủy trong 0–7 ngày trước ngày nhận phòng dự kiến; tỷ lệ này khác nhau thế nào giữa hai khách sạn và các phân khúc; kết luận có đổi với ngưỡng 3 hoặc 14 ngày không? | D3, D4, D5, D6 | `02_analysis.ipynb` | Đã phân tích |
| Q2 | Với booking Check-Out có ADR dương, ADR của nhóm đặt trước 181–365 ngày khác bao nhiêu so với nhóm 0–7 ngày khi so trong cùng khách sạn, tháng-năm nhận phòng và loại phòng đặt? | D4, D5, D6 | `02_analysis.ipynb` | Đã phân tích |
| Q3 | Giữa 09/2015–08/2016 và 09/2016–08/2017, ADR của booking Check-Out có ADR dương thay đổi thế nào ở từng khách sạn, và có nhất quán khi so cùng tháng và cùng loại phòng không? | D2, D4, D5, D6 | `02_analysis.ipynb` | Đã phân tích |
| Q4 | Tỷ lệ hủy của booking có mã quốc gia `PRT` và mã khác chênh lệch bao nhiêu điểm phần trăm trong cùng khách sạn × phân khúc; kết luận có đổi khi giữ một dòng đại diện cho mỗi nhóm giống hệt hoặc chỉ xét No Deposit không? | D4, D5, D6 | `02_analysis.ipynb` | Đã phân tích |
| Q5 | Booking `Non Refund` có tỷ lệ hủy cao hơn `No Deposit` bao nhiêu trong cùng khách sạn × phân khúc × nhóm lead time; chênh lệch có nhất quán khi thay đổi cách xử lý dữ liệu không? | D4, D5, D6 | `02_analysis.ipynb` | Đã phân tích |
| Q6 (ML) | Chỉ với đặc trưng có tại thời điểm dự đoán, Logistic Regression và Random Forest dự đoán việc hủy hoặc No-Show tốt hơn mô hình lớp phổ biến đến mức nào? | – | `03_ml_question.ipynb` | Đã phân tích |

Các câu phân tích bao phủ 5/6 tiêu chí (D2–D6); D1 chưa được dùng. Q1–Q5 có khoảng tin cậy bootstrap theo cụm; Q3 có CI cho phân tích chính và phương án bỏ trùng; kiểm tra thêm phân khúc không có CI riêng. Q4 có CI cho cả ba phương án, còn Q5 chỉ có CI cho phân tích chính. CI phản ánh bất định trong từng phương án, chưa bao gồm bất định do lựa chọn cách xử lý dữ liệu. Cụm là giả định làm việc, không phải mã booking/đoàn khách đã được xác nhận; chi tiết phương pháp nằm trong notebook.

## 5. Kết quả chính

### 5.1. Kết quả theo câu hỏi

Kết quả Q1–Q5 dưới đây đã được đối chiếu với lần chạy từ kernel sạch ngày 29/11/2026 của `02_analysis.ipynb`; Q6 theo lần chạy đã kiểm chứng ngày 28/11/2026 của `03_ml_question.ipynb`. Chi tiết, giả định và hạn chế xem trong từng notebook.

- **Q1.** 11,94% booking Canceled (5.135 / 43.017) bị hủy trong 0–7 ngày trước ngày đến (City 12,02%, Resort 11,68%). Sau khi so trong cùng phân khúc × nhóm lead time, chênh lệch City − Resort chỉ từ −0,9 đến +1,4 điểm phần trăm và đổi dấu theo ngưỡng 3/7/14 ngày; phân khúc Direct cao hơn các phân khúc khác 8,5–12,8 điểm phần trăm ở cả ba ngưỡng (CI 95% nằm trên 0); Corporate cao hơn ở ngưỡng 3 và 7 ngày nhưng CI rất rộng và chứa 0 ở ngưỡng 14 ngày. Đây là tỷ trọng trong số booking đã hủy, không phải nguy cơ hủy của booking đang còn hiệu lực.
- **Q2.** Với booking Check-Out có ADR dương, trong cùng khách sạn × tháng-năm × loại phòng, nhóm đặt trước 181–365 ngày có ADR thấp hơn nhóm 0–7 ngày **16,24% ở City (CI 95% −17,52% đến −15,16%)** và **18,34% ở Resort (CI −19,84% đến −16,99%)**. So sánh thô ở Resort cho chiều ngược lại (+17,66%). Nếu giữ booking ADR = 0, chênh lệch còn khoảng −11,2% (City) và −16,3% (Resort). Kết quả không đồng nhất: ở Resort, các ô chiếm 17,5% trọng số (chủ yếu phòng A ngoài mùa hè) có chiều ngược lại.
- **Q3.** ADR trung bình (booking Check-Out có ADR dương) tăng 13,82% (City) và 11,69% (Resort); tăng ở cả 12 tháng. Trong cùng tháng × loại phòng, mức tăng là 13,23% (CI 12,45–13,98%) và 10,87% (CI 9,65–12,16%). Khi thêm phân khúc vào ô, mức tăng còn 10,55% và 9,46% (không tính CI riêng). Khi bỏ dòng trùng, vẫn tăng 12,70% ở City (CI 95% 12,08–13,33%) và 12,09% ở Resort (CI 11,14–13,05%). Mẫu, tập ô và trọng số được xét lại theo cùng quy tắc cho từng phương án. Kết quả chưa xác định nguyên nhân tăng ADR.
- **Q4.** Trong cùng khách sạn × phân khúc, booking mã `PRT` hủy nhiều hơn mã khác **32,83 điểm phần trăm (CI 31,78–33,82)**; khi giữ một dòng đại diện cho mỗi nhóm giống hệt còn 17,55 (CI 95% 16,83–18,27), khi chỉ xét No Deposit còn 21,07 điểm phần trăm (CI 20,06–22,19). Chiều vững, độ lớn nhạy với phạm vi dữ liệu và cách xử lý; mức giảm không thể quy riêng cho dòng trùng hay Non Refund.
- **Q5.** Trong 19 ô khách sạn × phân khúc × lead time có đủ hai nhóm, Non Refund hủy nhiều hơn No Deposit **74,51 điểm phần trăm (CI 95% 71,81–76,38)** (các ô này chứa 98,5% Non Refund nhưng 23,5% No Deposit). Chiều giữ nguyên ở mọi phương án; trên cùng 9 ô, chênh lệch là 73,06 khi giữ và 80,94 khi bỏ dòng trùng. 92,9% booking Non Refund là bản lặp của một dòng xuất hiện trước đó (giống hệt ở cả 32 cột).
- **Q6.** Theo lịch triển khai nhân quả (`T_val = 2016-07-01`, `T_test = 2017-01-01`), trên tập Test gồm 26.565 booking được tạo từ 01/01/2017 (tỷ lệ hủy 31,63%; 0 booking tạo hoặc có trạng thái cuối trước mốc Test), mô hình chính được chọn từ Validation là `RandomForestClassifier` với Bộ A (24 đặc trưng giả định sẵn có lúc đặt theo phân tầng rủi ro snapshot, ngưỡng `t = 0,26`) đạt **F1 lớp hủy = 0,598** (**Precision = 0,471**, **Recall = 0,821**, **Average Precision = 0,597**, **ROC-AUC = 0,756**, **Brier = 0,182**), vượt xa `DummyClassifier` lớp phổ biến về F1 và AP (`F1 = 0,000`, `AP = 0,316`), vượt mốc luôn đoán hủy (`F1 = 0,481`) và nhỉnh hơn `LogisticRegression` Bộ A (`t = 0,22`: `F1 = 0,573`, `AP = 0,572`), dù Accuracy (`0,652`) thấp hơn mốc luôn đoán không hủy (`0,684`). Khi thêm 5 biến rủi ro cập nhật cao hơn (Bộ B), hiệu năng tăng lên `F1 = 0,6175–0,6254` (`AP = 0,6906–0,7115`) với `country`, `lead_time`, `total_of_special_requests`, `agent`, `deposit_type` dẫn đầu Permutation Importance. Các phép kiểm tra độ nhạy bổ trợ ghi nhận trên tập con hậu kiểm `booking_changes == 0` (`22.341` dòng, tỷ lệ hủy `34,93%`) đạt `ROC-AUC = 0,755`, `F1 = 0,626`, `AP = 0,628` và khi thử bỏ 2 cột lịch sử `previous_*` đạt `F1 = 0,6015`, `AP = 0,608`, `ROC-AUC = 0,763` (chỉ là bằng chứng quan sát có giới hạn, chưa chứng minh loại trừ rủi ro snapshot); còn khi bỏ dòng trùng 32 cột (`23.045` dòng, tỷ lệ hủy `27,76%`) hoặc gán trọng số cụm = 1 (tỷ lệ hủy `28,22%`), F1 còn `0,550–0,552` (`AP = 0,444–0,448`). Kết quả mang tính có điều kiện trên snapshot PMS và các cohort có chân trời `lead_time` giới hạn (CV fold cuối `<= 57` ngày, Validation `<= 173` ngày, Test `<= 241` ngày do dữ liệu dừng ở ngày đến 31/08/2017).

### 5.2. Phát hiện từ bước khám phá dữ liệu

- City Hotel chiếm khoảng 66% số booking và có tỷ lệ hủy cao hơn Resort Hotel (41,7% so với 27,8%). Tỷ lệ hủy tính cả Canceled và No-Show.
- Booking được đặt càng sớm thì tỷ lệ hủy càng cao, ở cả hai khách sạn.
- Booking đặt cọc Non Refund có tỷ lệ hủy khoảng 99,4%. Đây là kết quả bất ngờ nhất và cần kiểm tra thêm thời điểm ghi nhận `deposit_type`.
- Dữ liệu có 31.994 dòng trùng (26,8%) nhưng không có mã booking để xác minh, nên nhóm giữ nguyên các dòng này.
- `reservation_status` và `reservation_status_date` chứa thông tin kết quả của booking, nên không được dùng làm đầu vào cho mô hình dự đoán hủy.

## 6. Cấu trúc dự án

### 6.1. Thư mục và tệp chính

```text
Hotel_Booking_Demand_LTKHDL/
├── data/
│   ├── raw/
│   │   └── .gitkeep
│   └── processed/
│       └── .gitkeep
├── notebooks/
│   ├── 01_collection_exploration.ipynb
│   ├── 02_analysis.ipynb
│   └── 03_ml_question.ipynb
├── src/
│   ├── exploration_utils.py
│   ├── preprocessing.py
│   └── analysis_utils.py
├── .gitignore
├── environment.yml
├── LLM_USAGE.md
└── README.md
```

| Thành phần | Nội dung |
|---|---|
| `data/raw/` | CSV gốc tải từ Kaggle, được giữ nguyên trong quá trình phân tích. |
| `data/processed/` | Notebook 02 (mục 2) tạo `hotel_bookings_processed.csv`: dữ liệu tiền xử lý nền tảng gồm 119.390 dòng × 43 cột (32 cột gốc, trong đó `children` đổi sang `Int64`, `agent`/`company` sang mã chuỗi, `reservation_status_date` sang kiểu ngày; thêm 11 cột: `arrival_date`, `meal_clean`, cờ thiếu, cờ/mã dòng trùng và biến dẫn xuất mức dòng). File không xóa dòng, không điền giá trị thiếu; đọc lại bằng `load_processed` để giữ đúng kiểu. |
| `notebooks/` | Notebook 01 trình bày thu thập/EDA; notebook 02 trả lời Q1–Q5 và tổng kết; notebook 03 triển khai và đánh giá mô hình ML trả lời Q6. |
| `src/` | Chứa `exploration_utils.py` cho bảng và biểu đồ của notebook 01, cùng `preprocessing.py` và `analysis_utils.py` cho notebook 02–03; không có tệp `__init__.py`. |
| `environment.yml` | Tên môi trường Conda và phiên bản các thư viện cần dùng. |
| `LLM_USAGE.md` | Nhật ký sử dụng công cụ LLM và cách kiểm chứng nội dung được sử dụng. |

Cây thư mục trên mô tả các tệp được đưa lên Git; `.gitkeep` giữ lại hai thư mục dữ liệu. Các CSV trong `data/raw/` và `data/processed/` được loại khỏi Git theo `.gitignore`. Người chạy tải file raw theo mục 7.2; notebook 02 tạo lại `hotel_bookings_processed.csv` trong `data/processed/`.

### 6.2. Các hàm dùng lại trong src

| Module | Hàm | Vai trò |
|---|---|---|
| [`exploration_utils.py`](src/exploration_utils.py) | `plot_*`, `summarize_*`, `check_label_formats`, `find_special_labels`, `strongest_correlations` | Vẽ biểu đồ và lập bảng khám phá ở notebook 01. Các hàm nhận dữ liệu từ notebook, không tự đọc/ghi file hoặc sửa dữ liệu đầu vào; công thức IQR/z-score và điều kiện kiểm tra vẫn nằm trong notebook. |
| [`preprocessing.py`](src/preprocessing.py) | `report_rows`, `add_arrival_date`, `add_cluster_id`, `load_processed`, `RAW_COLUMNS`, `MONTH_NUMBER` | Báo số dòng sau lọc, tạo ngày nhận phòng, gán mã cụm cho các dòng giống nhau ở 32 cột gốc, và đọc lại file processed với đúng kiểu dữ liệu (`Int64`, mã chuỗi, ngày tháng). |
| [`analysis_utils.py`](src/analysis_utils.py) | `matched_gap`, `bootstrap_gap` | So sánh hai nhóm trong cùng ô điều kiện, tổng hợp có trọng số và tính khoảng tin cậy bootstrap theo cụm. |

Notebook 01 giữ cách chọn cột, các công thức và điều kiện kiểm tra, lời gọi hàm cùng phần nhận xét; phần vẽ và vòng lặp lập bảng nằm trong `exploration_utils.py`. Notebook 02 giữ các bước lọc theo từng câu hỏi, lời gọi hàm, bảng kết quả, biểu đồ và diễn giải. Việc import các module trong `src/` không tự đọc, ghi hoặc thay đổi dữ liệu.

Thư mục `src/` không cần tệp `__init__.py` trong cấu trúc hiện tại: Python 3.11 hỗ trợ import qua namespace package. Ô thiết lập của các notebook thêm thư mục gốc dự án vào `sys.path`, sau đó import các module hoặc hàm tương ứng.

## 7. Cách chạy project

### 7.1. Tạo môi trường

Cần cài Miniconda hoặc Anaconda và dùng terminal có lệnh `conda`. Từ thư mục gốc chứa `environment.yml`:

```bash
conda env create -f environment.yml
conda activate hotel-booking-demand
```

Tên môi trường khớp với `environment.yml` (Python 3.11 và các phiên bản thư viện cố định). Lần rà soát này kiểm tra cấu hình, chưa tạo lại môi trường Conda.

### 7.2. Tải dữ liệu

Tải `hotel_bookings.csv` từ [dataset của Jesse Mostipak trên Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand), giải nén và đặt vào `data/raw/`. Đường dẫn từ thư mục gốc phải là `data/raw/hotel_bookings.csv`; không đưa CSV lớn lên Git. Nếu file đã có đúng vị trí thì bỏ qua bước tải.

Hướng dẫn dùng tải thủ công vì Kaggle CLI không được khai báo trong `environment.yml`.

### 7.3. Chạy notebook

Sau khi kích hoạt môi trường, từ thư mục gốc mở Jupyter trong `notebooks/`:

```bash
cd notebooks
jupyter notebook
```

Chọn kernel Python của môi trường vừa kích hoạt, rồi dùng **Kernel → Restart & Run All** theo thứ tự:

1. `01_collection_exploration.ipynb` — đọc dữ liệu raw và khám phá dữ liệu.
2. `02_analysis.ipynb` — tự đọc raw, chạy tiền xử lý nền tảng (mục 2) và phân tích Q1–Q5. Notebook tạo `data/processed/hotel_bookings_processed.csv` tính từ thư mục gốc, đọc lại bằng `load_processed` để kiểm tra bản lưu, rồi Q1–Q5 dùng bản đọc lại này.
3. `03_ml_question.ipynb` — đọc `data/processed/hotel_bookings_processed.csv` (tạo từ mục 2.3 của notebook 02) bằng `load_processed`, kiểm tra các biến dẫn xuất có sẵn, chia Train/Validation/Test và CV theo lịch triển khai nhân quả, dựng `Pipeline`, huấn luyện, kiểm tra độ nhạy, đánh giá và trả lời Q6.

Notebook 01 không tạo file processed và notebook 02 không phụ thuộc biến trong kernel của notebook 01; notebook 03 chỉ phụ thuộc vào `data/processed/hotel_bookings_processed.csv` được tạo từ mục 2.3 của notebook 02. Giữ nguyên vị trí thư mục `src/` để các notebook import được hàm hỗ trợ; không cần chạy các module Python riêng. Cả ba notebook đều hỗ trợ mở từ thư mục gốc hoặc `notebooks/`.

## 8. Sử dụng công cụ LLM

[`LLM_USAGE.md`](LLM_USAGE.md) đã ghi nhật ký sử dụng công cụ LLM trong quá trình triển khai Q6 (công cụ đã dùng, nội dung đã hỏi, cách kiểm chứng và chỉnh sửa). Các thành viên tiếp tục rà soát và bổ sung phần sử dụng cho Q1–Q5 (nếu có) trước khi nộp.

## 9. Trạng thái hoàn thiện

| Hạng mục | Trạng thái đã kiểm tra và việc cần làm |
|---|---|
| Q6 — Machine Learning | Đã hoàn thành triển khai, chạy sạch từ kernel sạch và trả lời Q6 trong `03_ml_question.ipynb`. |
| Tổng kết/phản ánh | Tổng hợp kết quả Q1–Q6, hạn chế và hướng phát triển nằm tại mục 4.1–4.2 trong notebook 02. Phần 4.3 đã có nội dung của Võ Đăng Khoa và Trần Nhật Nam; còn một thành viên cần tự bổ sung. |
| Thông tin thành viên | Còn thiếu MSSV của hai thành viên; sinh viên điền và xác nhận phân công Q1–Q6 ở mục 2. |
| Slide | Chưa có `slides.pdf`; cần chuẩn bị theo yêu cầu nộp bài. |
| Nhật ký LLM | Đã cập nhật phần Q6 trong `LLM_USAGE.md`; cần rà soát lại và bổ sung cho Q1–Q5 (nếu có). |
