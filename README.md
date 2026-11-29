# Hotel Booking Demand
## Phân tích hành vi đặt phòng và hủy phòng khách sạn


Dự án tìm hiểu thời điểm hủy phòng, mối liên hệ giữa thời gian đặt trước và ADR, biến động ADR giữa hai giai đoạn, chênh lệch tỷ lệ hủy theo mã quốc gia và loại đặt cọc, cùng khả năng dự đoán hủy bằng học máy.

**Nội dung:**

- [Thành viên](#thanh-vien)
- [Dữ liệu](#du-lieu)
- [Câu hỏi](#cau-hoi)
- [Tổng kết và phản ánh](#tong-ket)
- [Notebook công khai liên quan](#tham-khao)
- [Cách chạy](#cach-chay)

<a id="thanh-vien"></a>
## 1. Thành viên

| MSSV | Họ và tên | Phần việc phụ trách |
|---|---|---|
| 231020300 | Nguyễn Trà My | Thu thập và khám phá dữ liệu; Câu hỏi 1 và 2 |
| 23120286 | Võ Đăng Khoa | Tiền xử lý chung; Câu hỏi 3 và 4 |
| 24120387 | Trần Nhật Nam | Câu hỏi 5 và 6 |

<a id="du-lieu"></a>
## 2. Bộ dữ liệu

**Hotel Booking Demand** là dữ liệu thực từ hệ thống quản lý khách sạn (Property Management System – PMS) của hai cơ sở tại Bồ Đào Nha:

- **Resort Hotel:** khách sạn nghỉ dưỡng ở Algarve, 40.060 booking.
- **City Hotel:** khách sạn thành phố ở Lisbon, 79.330 booking.
- **Quy mô:** 119.390 dòng × 32 cột; mỗi dòng là một booking, không phải một khách hàng.
- **Ngày đến dự kiến:** từ 01/07/2015 đến 31/08/2017.
- **Nội dung:** lịch lưu trú, thời gian đặt trước, số khách, loại phòng, ADR, phân khúc thị trường, kênh phân phối, đặt cọc và trạng thái booking.

Nhóm chọn dữ liệu để tìm hiểu các mẫu hình đặt/hủy phòng có thể hỗ trợ lập kế hoạch vận hành khách sạn, đồng thời thực hành quy trình kiểm tra chất lượng, xử lý, phân tích và trực quan hóa dữ liệu.

**Nguồn và giấy phép:**

- **Nguồn tải:** [Hotel Booking Demand trên Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand), do Jesse Mostipak phân phối lại.
- **Tác giả gốc:** Nuno Antonio, Ana de Almeida và Luis Nunes.
- **Công bố:** Antonio, N., de Almeida, A., & Nunes, L. (2019). *Hotel booking demand datasets*. Data in Brief, 22, 41–49. [DOI: 10.1016/j.dib.2018.11.126](https://doi.org/10.1016/j.dib.2018.11.126).
- **Giấy phép dữ liệu gốc:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), theo [bài công bố gốc](https://pmc.ncbi.nlm.nih.gov/articles/PMC6297060/). Khi sử dụng hoặc chia sẻ lại cần ghi nhận tác giả, dẫn nguồn và nêu rõ các chỉnh sửa.

<a id="cau-hoi"></a>
## 3. Câu hỏi nghiên cứu

| Câu | Câu hỏi | Người phụ trách |
|---|---|---|
| Q1 | Trong các booking bị hủy (`Canceled`), bao nhiêu phần trăm bị hủy sát ngày nhận phòng (còn tối đa 7 ngày)? Tỷ trọng này khác nhau thế nào giữa hai khách sạn và các phân khúc thị trường, và kết luận có đổi khi dùng ngưỡng 3 hoặc 14 ngày không? | Nguyễn Trà My |
| Q2 | Với booking đã lưu trú (`Check-Out`) có ADR dương, ADR trung bình của nhóm đặt trước 6–12 tháng (181–365 ngày) chênh bao nhiêu (đơn vị tiền/đêm và %) so với nhóm đặt trong vòng 1 tuần (0–7 ngày), khi so trong cùng khách sạn, tháng-năm nhận phòng và loại phòng đặt? | Nguyễn Trà My |
| Q3 | Giữa hai giai đoạn P1 (09/2015–08/2016) và P2 (09/2016–08/2017), ADR của những booking đã lưu trú (`Check-Out`) có ADR dương thay đổi như thế nào ở từng khách sạn? Xu hướng đó có nhất quán khi so sánh cùng tháng và cùng loại phòng đặt không? | Võ Đăng Khoa |
| Q4 | Tỷ lệ hủy của booking được ghi nhận mã quốc gia `PRT` và booking có mã quốc gia khác chênh lệch như thế nào khi so sánh trong cùng khách sạn và phân khúc thị trường? Kết luận có thay đổi khi bỏ các lần xuất hiện trùng sau dòng đầu tiên hoặc khi chỉ xét booking No Deposit không? | Võ Đăng Khoa |
| Q5 | Booking `Non Refund` có tỷ lệ hủy cao hơn `No Deposit` bao nhiêu khi so sánh trong cùng khách sạn, phân khúc thị trường và khoảng thời gian đặt trước? Chênh lệch này có còn nhất quán khi thay đổi cách xử lý dữ liệu không? | Trần Nhật Nam |
| Q6 — ML | Ngay khi một booking được tạo, với tập đặc trưng giả định sẵn có tại thời điểm đặt phòng (Bộ A), `LogisticRegression` và `RandomForestClassifier` dự đoán booking đó cuối cùng có bị hủy hoặc No-Show hay không tốt hơn mô hình cơ sở (luôn đoán lớp phổ biến, kèm đối chiếu luôn đoán hủy) đến mức nào? | Trần Nhật Nam |


<a id="tong-ket"></a>
## 4. Tổng kết và phản ánh 

### 4.1. Năm phát hiện chính

1. **Q1 — Hủy sát ngày chiếm 11,94% trong số booking đã hủy.** Có **5.135/43.017 booking Canceled** bị hủy khi còn tối đa bảy ngày trước ngày nhận phòng. Tỷ trọng của City là 12,02%, Resort 11,68%; chiều chênh lệch đổi khi thay ngưỡng 3/7/14 ngày. Khi chia theo lead time, từ 31 ngày trở lên, Direct cao hơn Online TA, Offline TA/TO và Groups theo các CI riêng lẻ; tại 15–30 ngày, chỉ chênh lệch với Online TA có CI không chứa 0. Đây là tỷ trọng trong số booking đã hủy, không phải nguy cơ hủy của booking đang còn hiệu lực.

2. **Q2 — ADR đặt sớm thấp hơn sau khi so trong cùng điều kiện, nhưng so thô ở Resort cho chiều ngược lại.** Với booking Check-Out có ADR dương, nhóm 181–365 ngày thấp hơn nhóm 0–7 ngày **18,70 đơn vị tiền/đêm ở City** (CI 95%: −20,25 đến −17,36), tương đương **16,2%**; tại Resort thấp hơn **17,17** (CI: −18,70 đến −15,86), tương đương **18,3%**. So thô ở Resort lại cho nhóm đặt sớm cao hơn 17,7%. Kết luận chung không áp dụng đồng đều cho các phân khúc; Groups tại Resort có chiều ngược lại.

3. **Q3 — ADR tăng giữa hai giai đoạn đủ 12 tháng.** Từ P1 (09/2015–08/2016) sang P2 (09/2016–08/2017), ADR trung bình thô tăng **13,82% ở City** và **11,69% ở Resort**. Trong cùng tháng × loại phòng đặt, mức tăng là **13,23%** (CI 95%: 12,45–13,98%) và **10,87%** (CI: 9,65–12,16%). Chiều tăng vẫn giữ khi thêm phân khúc hoặc bỏ dòng trùng, nhưng chưa xác định được nguyên nhân tăng giá.

4. **Q4–Q5 — Dòng trùng và cơ cấu booking ảnh hưởng mạnh đến mức chênh lệch hủy; Non Refund là phát hiện bất ngờ nhất.** Với Q4, chênh lệch PRT − mã khác trong cùng khách sạn × phân khúc là **32,83 điểm phần trăm** (CI 95%: 31,78–33,82), nhưng còn **17,55** khi bỏ dòng trùng. Với Q5, tỷ lệ hủy thô của Non Refund là **99,4%**, trong khi 92,9% dòng của nhóm này là bản lặp sau dòng đầu. So trong cùng khách sạn × phân khúc × nhóm lead time, Non Refund hủy **99,10%** so với **24,58%** ở No Deposit, chênh **74,51 điểm phần trăm** (CI: 71,81–76,38). Các ô chính chỉ bao phủ 23,5% No Deposit. Hai câu đều là phân tích quan sát, chưa chứng minh quốc tịch hay chính sách đặt cọc gây ra khác biệt.

5. **Q6 — Random Forest cải thiện F1 lớp hủy so với baseline, nhưng còn nhiều cảnh báo nhầm.** Mô hình chính là **Random Forest Bộ A**, ngưỡng **0,26** chọn bằng Validation. Trên **26.565 booking Test**, mô hình đạt **F1 = 0,5983; Precision = 0,4708; Recall = 0,8205; AP = 0,5970; ROC-AUC = 0,7561; Brier = 0,1818**. F1 của Logistic Regression Bộ A là 0,5725, baseline luôn đoán không hủy là 0 và luôn đoán hủy là 0,4806. Mô hình bắt được **6.894/8.402 ca hủy**, bỏ sót 1.508 ca và cảnh báo nhầm 7.750 ca; khoảng 53% cảnh báo là nhầm. Kết quả chỉ được diễn giải dưới giả định snapshot của Bộ A, chưa đủ để tự động từ chối phòng hoặc quyết định mức overbooking.

### 4.2. Hạn chế

- **Dữ liệu và phạm vi:** chỉ gồm hai khách sạn ở Bồ Đào Nha trong 07/2015–08/2017; thiếu mã booking/khách/đoàn và dữ liệu bối cảnh bên ngoài. Không thể xem mẫu là đại diện ngẫu nhiên cho toàn bộ thị trường.
- **Dòng trùng:** chưa xác minh được dòng giống hệt là lỗi lặp hay các booking thực khác nhau. Giữ/bỏ trùng thay đổi cơ cấu mẫu, trọng số và tỷ lệ lớp.
- **So sánh trong ô:** chỉ kiểm soát các biến đưa vào ô; các yếu tố khác vẫn có thể gây nhiễu. Một phần booking nằm ngoài tập ô đủ điều kiện, nên kết luận chỉ áp dụng cho phạm vi được báo.
- **Khoảng tin cậy:** bootstrap giả định các cụm dòng giống hệt độc lập và giữ cố định tập ô/trọng số. Các booking cùng đoàn nhưng khác vài cột vẫn có thể phụ thuộc nhau. CI không phản ánh mọi bất định do lựa chọn xử lý; các CI riêng lẻ chưa điều chỉnh cho nhiều phép so sánh. Q5 chỉ có CI cho phân tích chính.
- **ADR:** Q2–Q3 tập trung vào booking Check-Out có ADR dương. Trung bình tính theo booking, không có trọng số số đêm và không đồng nghĩa doanh thu thực thu; CSV không ghi đơn vị tiền tệ.
- **Đặc trưng lúc dự đoán:** CSV là snapshot PMS, chưa chứng minh mọi giá trị Bộ A bất biến từ lúc đặt. Tập con `booking_changes == 0` và thử bỏ `previous_*` chỉ là kiểm tra độ nhạy, không loại trừ hoàn toàn rủi ro snapshot.
- **Đánh giá Q6:** các tập có giới hạn lead time và tỷ lệ lớp khác nhau; thiếu mã khách/đoàn nên không loại trừ hoàn toàn Group Leakage. Test của thiết kế theo ngày đến trước đó từng được quan sát, nên kết quả hiện tại không phải kiểm định mù trên dữ liệu hoàn toàn mới.

### 4.3. Hướng phát triển

- Thu thập mã booking/khách/đoàn và nhật ký thay đổi có dấu thời gian để xác minh dòng trùng, giá trị ban đầu và thời điểm nhãn đã được biết.
- Bổ sung công suất phòng, điều kiện hợp đồng, giá thị trường và bối cảnh theo thời gian để kiểm tra các yếu tố chưa được kiểm soát ở Q2–Q4.
- Đánh giá Q6 trên dữ liệu tương lai độc lập, với đủ thời gian theo dõi kết cục; kiểm tra theo khách/đoàn khi có mã định danh.
- Hiệu chuẩn xác suất và lượng hóa chi phí FP/FN trước khi thử nghiệm hỗ trợ quản lý doanh thu.
- Mở rộng Q1 sang nguy cơ hủy của booking còn hiệu lực và đánh giá thực nghiệm hiệu quả của việc nhắc xác nhận.

### 4.4. Phản ánh cá nhân 

#### Nguyễn Trà My — 231020300

**Phần việc:** thu thập và khám phá dữ liệu; Q1, Q2.


- **Khó khăn:** Em gặp khó khăn khi phân biệt giá trị ngoại lai thật với giá trị bất thường do ghi nhận, và khi so sánh dữ liệu vì số liệu thô dễ gây hiểu nhầm do bị nhiễu bởi các yếu tố khác
- **Cách vượt qua:** Em xử lý bằng cách đối chiếu nhiều tiêu chí (IQR, z-score, ý nghĩa của từng cột) và so sánh trong cùng điều kiện, rồi thử đổi cách chia nhóm để kiểm tra lại kết quả.
- **Điều học được:** Em hiểu rõ hơn cách kiểm tra chất lượng dữ liệu trước khi phân tích, cách dùng pandas để nhóm và so sánh dữ liệu, và ý nghĩa của khoảng tin cậy bootstrap. Em nhận ra số liệu thô dễ dẫn đến kết luận sai nếu không kiểm soát các yếu tố gây nhiễu, và cần nói rõ hạn chế của kết quả.
- **Sử dụng LLM:** Trong quá trình thực hiện phần khám phá dữ liệu, Q1 và Q2, em có sử dụng Claude để tham khảo các khái niệm liên quan đến phân tích dữ liệu như IQR, z-score, bootstrap theo cụm và khoảng tin cậy. Em cũng tham khảo cách tổ chức notebook sao cho người đọc dễ theo dõi, cũng như cách dùng một số hàm trong pandas để tạo biến, phân nhóm và kiểm tra độ nhạy khi đổi ngưỡng, và giải thích lỗi trong mã Python.

#### Võ Đăng Khoa — 23120286

**Phần việc:** tiền xử lý chung; Q3, Q4.

- **Khó khăn:** [Tự điền.]
- **Cách vượt qua:** [Tự điền.]
- **Điều học được:** [Tự điền.]
- **Sử dụng LLM:** [Tự điền công cụ, nội dung đã hỏi và cách kiểm chứng; ghi rõ nếu không sử dụng.]

#### Trần Nhật Nam — 24120387

**Phần việc:** Q5, Q6.

- **Khó khăn:** [Tự điền.]
- **Cách vượt qua:** [Tự điền.]
- **Điều học được:** [Tự điền.]
- **Sử dụng LLM:** [Tự điền công cụ, nội dung đã hỏi và cách kiểm chứng; ghi rõ nếu không sử dụng.]

<a id="tham-khao"></a>
## 5. Notebook công khai liên quan

Hotel Booking Demand đã có các phân tích công khai về ADR, mùa vụ, loại đặt cọc và dự đoán hủy phòng. Bảng dưới chỉ ra nội dung liên quan và phần khác biệt của nhóm.

### 5.1. Các notebook liên quan

| Nguồn | Nội dung liên quan | Câu hỏi liên quan | Điểm khác biệt của nhóm |
|---|---|---|---|
| **alwin-saji-as** — [Hotel Booking Demand Analysis](https://github.com/alwin-saji-as/Hotel-Demand-Dataset-Analysis/blob/8dc9c69bee343bd839aad19cbc000fe95d87d76d/Notebook/Hotel_booking_analysis.ipynb) | Bỏ dòng trùng; phân tích ADR theo khách sạn × mùa và tỷ lệ hủy theo khách sạn × loại đặt cọc. Đã ghi nhận Non Refund có tỷ lệ hủy cao. | Q2, Q3, Q5 | Q2 so nhóm đặt trước 181–365 với 0–7 ngày trong cùng khách sạn × tháng-năm × loại phòng. Q3 so hai giai đoạn 12 tháng trong cùng tháng × loại phòng. Q5 so Non Refund với No Deposit trong cùng khách sạn × phân khúc × lead time, có CI bootstrap theo cụm và kiểm tra giữ/bỏ dòng trùng. |
| **Rand Majed Salem (Randsalem19)** — [Hotel Booking Demand: Exploratory Analysis, Hypothesis Testing, and ML Preparation](https://github.com/Randsalem19/hotel-booking-demand-analysis/blob/d0e8ba5d6eb5b029f2ce898c636c3f452329039f/hotel-booking-demand-analysis/notebooks/Hotel_Booking_Demand_EDA.ipynb) | Giữ dòng trùng; so lead time giữa booking hủy/không hủy bằng Welch t-test và CI, kiểm định đặt cọc–hủy bằng chi-square/Cramér's V. Có Pipeline Logistic Regression, loại hai cột trạng thái kết quả và chia ngẫu nhiên phân tầng 80/20. | Q1, Q5, Q6 | Q1 đo số ngày từ lúc hủy đến ngày đến dự kiến, khác với lead time lúc đặt. Q5 đo chênh lệch trong cùng ô điều kiện, có CI theo cụm và kiểm tra độ vững. Q6 so hai mô hình với DummyClassifier, dùng CV theo thời gian và chọn ngưỡng trên Validation. |
| **Vishwa0611** — [Hotel Booking Cancellations — Project Overview](https://github.com/Vishwa0611/Hotel-Booking-Analysis/blob/b6b28d14b1b674593a0107f1fe496b21239255c2/analysis%20and%20cleaning.ipynb) | Khám phá hủy theo lead time, đặt cọc và tháng đến; huấn luyện Logistic Regression và Random Forest với chia ngẫu nhiên phân tầng 80/20. | Q1, Q5, Q6 | Q1 xét khoảng cách từ ngày hủy tới ngày đến và các ngưỡng 3/7/14 ngày. Q5 kiểm soát khách sạn, phân khúc và nhóm lead time. Q6 đặt tiền xử lý trong Pipeline, chia Train/Validation/Test theo lịch triển khai, tuning bằng CV chỉ trên Train, rồi phân tích lỗi và kiểm tra độ nhạy. |


### 5.2. Bài báo nghiên cứu liên quan

| Nguồn | Nội dung liên quan | Câu hỏi liên quan | Điểm khác biệt của nhóm |
|---|---|---|---|
| **Kai-Sheng Song (2021)** — [Simultaneous statistical modelling of excess zeros, over/underdispersion, and multimodality with applications in hotel industry](https://pmc.ncbi.nlm.nih.gov/articles/PMC9042022/) | Nghiên cứu thời gian từ lúc hủy đến ngày nhận phòng trên dữ liệu hai khách sạn; xét các lượt hủy trong 30 ngày trước ngày đến và xây dựng mô hình Hermite tổng quát có thành phần tăng xác suất tại 0, với biến số đêm và log(ADR). | Q1 | Q1 của nhóm mô tả tỷ trọng hủy sát ngày trong số booking Canceled, so theo khách sạn/phân khúc, kiểm soát khoảng lead time, tính CI bootstrap theo cụm và thử ngưỡng 3/7/14 ngày. Nhóm không xây dựng mô hình Hermite. |
| **Dan Yang & Xiaoling Miao (2024)** — [Predicting hotel booking cancellations using tree-based neural network](https://doi.org/10.7717/peerj-cs.2473) | Kết hợp mô hình cây với mạng nơ-ron để dự đoán hủy phòng; chia Train/Test 75/25 theo thời gian và dùng time-series CV trên Train. | Q6 | Q6 của nhóm dùng Logistic Regression và Random Forest cùng các baseline DummyClassifier, không xây dựng TNN. Nhóm chia thêm Validation để chọn mô hình/ngưỡng, dùng lịch tạo booking và thời điểm nhãn khả dụng, đối chiếu Bộ A/B, phân tích lỗi và kiểm tra độ nhạy với snapshot/dòng trùng. |

Thời điểm hủy ở Q1, mùa vụ ADR ở Q2–Q3 và hiện tượng Non Refund ở Q5 đã có các nghiên cứu/phân tích trước. Phần bổ sung của nhóm nằm ở phạm vi câu hỏi, so sánh có kiểm soát, báo độ bao phủ, CI và kiểm tra độ vững; các kết quả vẫn là liên hệ quan sát.

<a id="cach-chay"></a>
## 6. Cách chạy

### 6.1. Tạo môi trường

Mở terminal hỗ trợ Conda tại thư mục gốc dự án:

```bash
conda env create -f environment.yml
conda activate hotel-booking-demand
```

Ở lần sử dụng sau chỉ cần kích hoạt lại môi trường. Trong VS Code hoặc Jupyter, chọn kernel **hotel-booking-demand**, tương ứng Python 3.11 và các phiên bản trong `environment.yml`. Kích hoạt terminal không tự bảo đảm notebook đang dùng đúng kernel.

### 6.2. Chuẩn bị dữ liệu và mở notebook

Tải dữ liệu từ [Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand), giải nén và đặt CSV tại:

```text
data/raw/hotel_bookings.csv
```

Giữ nguyên các thư mục `data/`, `notebooks/` và `src/`. Có thể mở notebook trực tiếp trong VS Code hoặc chạy từ thư mục gốc:

```bash
jupyter notebook
```

### 6.3. Thứ tự thực hiện

1. [01_collection_exploration.ipynb](notebooks/01_collection_exploration.ipynb): đọc raw, trình bày thu thập và khám phá.
2. [02_analysis.ipynb](notebooks/02_analysis.ipynb): đọc raw độc lập, tiền xử lý chung, tạo và kiểm tra `data/processed/hotel_bookings_processed.csv`, rồi trả lời Q1–Q5.
3. [03_ml_question.ipynb](notebooks/03_ml_question.ipynb): đọc processed, kiểm tra biến dẫn xuất, chia tập, huấn luyện, đánh giá và trả lời Q6.

Chọn **Restart Kernel → Run All**, đợi hoàn tất rồi lưu từng notebook. Notebook 02 không phụ thuộc biến trong kernel notebook 01; notebook 03 cần file processed do mục 2.3 của notebook 02 tạo. Các ô thiết lập hỗ trợ thư mục làm việc là thư mục gốc hoặc `notebooks/`.

Q6 chạy nhiều cấu hình GridSearchCV và các kiểm tra bổ sung nên có thể mất nhiều thời gian. Sau khi chạy lại, đối chiếu output với các con số viết trong Markdown; các đoạn giải thích không tự cập nhật.
