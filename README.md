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
| 23120300 | Nguyễn Trà My | Thu thập và khám phá dữ liệu; Câu hỏi 1 và 2; Làm slide |
| 23120286 | Võ Đăng Khoa | Tiền xử lý chung; Câu hỏi 3 và 4; Làm slide |
| 24120387 | Trần Nhật Nam | Câu hỏi 5 và 6; Làm slide |

**Link GitHub:** [Hotel Booking Demand](https://github.com/Denoa205/Hotel_Booking_Demand_LTKHDL.git)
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

1. **Q1 — Hủy sát ngày chỉ chiếm một phần nhỏ trong số booking đã hủy.** Tỷ trọng này khác nhau giữa các phân khúc và thay đổi theo cách xác định thời điểm sát ngày.

2. **Q2 — Booking đặt sớm có ADR thấp hơn khi so sánh trong cùng điều kiện.** Tuy nhiên, xu hướng này không giống nhau ở mọi phân khúc, nên so sánh tổng thể có thể gây hiểu nhầm.

3. **Q3 — ADR tăng ở cả hai khách sạn trong giai đoạn sau.** Xu hướng tăng vẫn xuất hiện khi so sánh cùng tháng và loại phòng, nhưng chưa đủ cơ sở để giải thích nguyên nhân.

4. **Q4–Q5 — Tỷ lệ hủy khác nhau theo nhóm quốc gia và loại đặt cọc.** Phát hiện bất ngờ nhất là nhóm Non Refund có tỷ lệ hủy cao. Mức chênh lệch còn phụ thuộc vào cơ cấu booking và cách xử lý dòng trùng.

5. **Q6 — Random Forest cho kết quả dự đoán hủy tốt hơn mô hình cơ sở.** Tuy vậy, mô hình vẫn còn nhiều cảnh báo nhầm và cần được kiểm chứng thêm trước khi áp dụng thực tế.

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

#### Nguyễn Trà My — 23120300

**Phần việc:** thu thập và khám phá dữ liệu; Q1, Q2.


- **Khó khăn:** Em gặp khó khăn khi phân biệt giá trị ngoại lai thật với giá trị bất thường do ghi nhận, và khi so sánh dữ liệu vì số liệu thô dễ gây hiểu nhầm do bị nhiễu bởi các yếu tố khác
- **Cách vượt qua:** Em xử lý bằng cách đối chiếu nhiều tiêu chí (IQR, z-score, ý nghĩa của từng cột) và so sánh trong cùng điều kiện, rồi thử đổi cách chia nhóm để kiểm tra lại kết quả.
- **Điều học được:** Em hiểu rõ hơn cách kiểm tra chất lượng dữ liệu trước khi phân tích, cách dùng pandas để nhóm và so sánh dữ liệu, và ý nghĩa của khoảng tin cậy bootstrap. Em nhận ra số liệu thô dễ dẫn đến kết luận sai nếu không kiểm soát các yếu tố gây nhiễu, và cần nói rõ hạn chế của kết quả.
- **Sử dụng LLM:** Trong quá trình thực hiện phần khám phá dữ liệu, Q1 và Q2, em có sử dụng ChatGPT, Claude, Codex để tham khảo các khái niệm liên quan đến phân tích dữ liệu như IQR, z-score, bootstrap theo cụm và khoảng tin cậy. Em cũng tham khảo cách tổ chức notebook sao cho người đọc dễ theo dõi, cũng như cách dùng một số hàm trong pandas để tạo biến, phân nhóm và kiểm tra độ nhạy khi đổi ngưỡng, và giải thích lỗi trong mã Python.

#### Võ Đăng Khoa — 23120286

**Phần việc:** tiền xử lý chung; Q3, Q4.

- **Khó khăn:** Em gặp khó khăn trong việc chuẩn hóa kiểu dữ liệu, xử lý giá trị thiếu, xác định các dòng trùng lặp và đảm bảo tính nhất quán giữa các notebook. Ngoài ra, việc so sánh ADR và tỷ lệ hủy đặt phòng ở Q3, Q4 có thể bị ảnh hưởng bởi các yếu tố gây nhiễu.
- **Cách vượt qua:** Em kiểm tra ý nghĩa từng thuộc tính trước khi xử lý, giữ lại các giá trị thiếu và dòng giống hệt khi chưa đủ căn cứ loại bỏ. Đồng thời, em thực hiện so sánh trong cùng điều kiện và kiểm tra độ vững của kết quả khi thay đổi cách xử lý dữ liệu.
- **Điều học được:** Em hiểu rõ hơn về quy trình tiền xử lý dữ liệu, cách sử dụng pandas, quản lý dữ liệu dùng chung, phương pháp Bootstrap, trọng số và khoảng tin cậy 95%. Em cũng học được cách hạn chế ảnh hưởng của các yếu tố gây nhiễu và không đưa ra kết luận vượt quá bằng chứng dữ liệu.
- **Sử dụng LLM:** Em sử dụng ChatGPT để tìm hiểu các kiến thức về tiền xử lý dữ liệu, phương pháp thống kê để trả lời câu hỏi Q3, Q4. Em dùng Claude để tham khảo cách tổ chức notebook và các thao tác pandas. Và em dùng Codex để kiểm tra lỗi code, tính nhất quán của dữ liệu và sự tương thích giữa các notebook.

#### Trần Nhật Nam — 24120387

**Phần việc:** Q5, Q6.

- **Khó khăn:** Ở Q6, em gặp khó khăn lớn nhất ở chỗ chia tập theo ngày đến ban đầu làm nhiều booking trong Test thực ra được đặt trước mốc mô hình, cũng như dữ liệu CSV là snapshot nên khó khẳng định tuyệt đối mọi biến đều giữ nguyên từ lúc đặt. Ngoài ra, việc tinh chỉnh mô hình song song lồng nhau làm notebook chạy chậm và ngưỡng xác suất mặc định không phù hợp khi lớp mất cân bằng.
- **Cách vượt qua:** Em khắc phục bằng cách chuyển sang chia tập và 4-fold CV theo lịch triển khai nhân quả (`expected_checkout < T` và `booking_date >= T`), phân tầng rủi ro snapshot cho Bộ A kèm kiểm tra độ nhạy (`booking_changes == 0`, bỏ `previous_*`). Đồng thời, em tắt song song lồng nhau ở `RandomForestClassifier`, chọn ngưỡng xác suất trên Validation và rút gọn phần code trong notebook mà vẫn giữ nguyên kết quả.
- **Điều học được:** Qua quá trình thực hiện Q6, em hiểu rõ hơn cách đóng gói điền thiếu, mã hóa, chuẩn hóa và gộp mức hiếm vào scikit-learn Pipeline chỉ fit trên Train, đồng thời nhận ra sự khác biệt giữa chia theo ngày đến và lịch triển khai thật khi dự đoán lúc tạo booking. Em cũng nắm được cách dùng Precision, Recall, F1 và Average Precision (AP) thay cho Accuracy khi lớp mất cân bằng, biết kiểm tra ảnh hưởng của tỷ lệ lớp và dòng trùng, phân tích lỗi theo nhóm con và đọc permutation importance cũng như hệ số log-odds một cách thận trọng.
- **Sử dụng LLM:** Trong quá trình thực hiện Q6, em sử dụng Antigravity (Gemini) để hỗ trợ giải thích khái niệm, rà soát lỗi rò rỉ thời gian và giả định snapshot, gợi ý cấu trúc Pipeline, CV theo lịch triển khai nhân quả, phân tích lỗi, sửa lỗi chạy chậm với GridSearchCV và rút gọn mã nguồn. Mọi ô code trong notebook đều do em tự kiểm tra, tự chạy lại từ kernel sạch và đối chiếu phần kết luận dựa trên kết quả thực tế (chi tiết ghi trong `LLM_USAGE.md`).

<a id="tham-khao"></a>
## 5. Notebook công khai liên quan

Hotel Booking Demand đã có các phân tích công khai về ADR, mùa vụ, loại đặt cọc và dự đoán hủy phòng. Bảng dưới chỉ ra nội dung liên quan và phần khác biệt của nhóm.

### 5.1. Các notebook liên quan

| Nguồn | Nội dung liên quan | Câu hỏi liên quan | Điểm khác biệt của nhóm |
|---|---|---|---|
| **alwin-saji-as** — [Hotel Booking Demand Analysis](https://github.com/alwin-saji-as/Hotel-Demand-Dataset-Analysis/blob/8dc9c69bee343bd839aad19cbc000fe95d87d76d/Notebook/Hotel_booking_analysis.ipynb) | Bỏ dòng trùng; phân tích ADR theo khách sạn × mùa và tỷ lệ hủy theo khách sạn × loại đặt cọc. Đã ghi nhận Non Refund có tỷ lệ hủy cao. | Q2, Q3, Q5 | Q2 so nhóm đặt trước 181–365 với 0–7 ngày trong cùng khách sạn × tháng-năm × loại phòng. Q3 so hai giai đoạn 12 tháng trong cùng tháng × loại phòng. Q5 so Non Refund với No Deposit trong cùng khách sạn × phân khúc × lead time, có CI bootstrap theo cụm và kiểm tra giữ/bỏ dòng trùng. |
| **Rand Majed Salem (Randsalem19)** — [Hotel Booking Demand: Exploratory Analysis, Hypothesis Testing, and ML Preparation](https://github.com/Randsalem19/hotel-booking-demand-analysis/blob/d0e8ba5d6eb5b029f2ce898c636c3f452329039f/hotel-booking-demand-analysis/notebooks/Hotel_Booking_Demand_EDA.ipynb) | Giữ dòng trùng; so lead time giữa booking hủy/không hủy bằng Welch t-test và CI, kiểm định đặt cọc–hủy bằng chi-square/Cramér's V. Có Pipeline Logistic Regression, loại hai cột trạng thái kết quả và chia ngẫu nhiên phân tầng 80/20. | Q1, Q5, Q6 | Q1 đo số ngày từ lúc hủy đến ngày đến dự kiến, khác với lead time lúc đặt. Q5 đo chênh lệch trong cùng ô điều kiện, có CI theo cụm và kiểm tra độ vững. Q6 so hai mô hình với DummyClassifier, dùng CV theo thời gian và chọn ngưỡng trên Validation. |
| **Marta Castrillo (marta99), Kaggle** — [Hotel Booking Demand EDA & Visualization](https://www.kaggle.com/code/marta99/hotel-booking-demand-eda-visualization) | Notebook khám phá và trực quan hóa bộ dữ liệu Hotel Booking Demand bằng Python. | Phần khám phá dữ liệu | Nhóm dùng khám phá dữ liệu làm cơ sở xây dựng Q1–Q5: xác định rõ phạm vi booking, so sánh trong cùng điều kiện, lượng hóa bất định bằng CI bootstrap theo cụm và kiểm tra độ vững khi thay đổi lựa chọn xử lý. |
| **Sanjana Kothari (sanjana08), Kaggle** — [Hotel Booking Cancellation Prediction](https://www.kaggle.com/code/sanjana08/hotel-booking-cancellation-prediction) | Notebook dự đoán hủy phòng trên bộ dữ liệu Hotel Booking Demand, gồm các phần thu thập dữ liệu, EDA, xây dựng đặc trưng, mô hình và kết quả. | Q6 | Q6 của nhóm tập trung vào dự đoán ngay khi booking được tạo, với tập đặc trưng Bộ A giả định sẵn có tại thời điểm đó. Nhóm so Logistic Regression và Random Forest với DummyClassifier, chia Train/Validation/Test theo lịch triển khai, tuning bằng CV theo thời gian trên Train và chọn ngưỡng trên Validation; đồng thời phân tích lỗi và kiểm tra độ nhạy với snapshot/dòng trùng. |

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
