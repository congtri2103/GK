# AUDIT – thiết kế lại bộ slide 35 trang thành 31 trang

Khảo sát ngày 28/11/2026 theo yêu cầu thiết kế lại cho bài 10–15 phút. Mốc cũ là **main.pdf 35 trang ngay trước lần sửa này**, không phải nguồn 41 trang ban đầu.

## Khảo sát, biên dịch và sao lưu

- Entry chính: `Slide_Apache_Spark_Beamer_Overleaf/main.tex`. XeLaTeX được cấu hình trong `.latexmkrc`; lệnh một bước: `./Slide_Apache_Spark_Beamer_Overleaf/build.sh`.
- Bản v35 dùng `unicode-vn.tex`, `theme.tex`, các file `sections/00_mo_dau.tex`, `01_big_data.tex`, `02_spark.tex`, `02b_spark.tex`, `03_ung_dung.tex`, `application_frames.tex`, `03_so_sanh.tex`, `04_tong_ket.tex`. Không có bib riêng.
- Hai ảnh JPEG ở `figures/`; hai CSV đầu ra và `formatted_plan.txt` ở `data/`. Không có bốn CSV Northwind đầu vào, mã ứng dụng hoặc fixture tiny.
- Font VnTeX CMSS/CMR/CMTT, `sparkvnss17.pfb/.tfm`, bảng Unicode→T5; 12 pt, 4:3, bảng màu xanh và footer tự động.
- Đã biên dịch thử v35 bằng Tectonic 0.17.0 (engine XeTeX). Không có box tràn, thiếu glyph hay cảnh báo LaTeX; có một thông báo xdvipdfmx về toán tử Type 1 seac cũ.
- **main.v35.tex** giữ nguyên entry cũ. Bản sao đầy đủ, có thể dựng độc lập từ thư mục của nó: `archive/v35-20261128/`, gồm mọi nguồn phụ, font, ảnh, PDF, log v35 và tài liệu cũ. Chỉ entry `main.v35.tex` không đủ để dựng lại bố cục cũ với các section đã được viết lại; dùng thư mục archive để tái lập v35.
- Đã đọc toàn bộ 35 frame và PDF trước khi viết lại. Bìa hiện tại giữ nguyên nội dung và mã nguồn frame so với v35.

## Ánh xạ slide v35 sang bản mới

| Slide cũ | Tiêu đề cũ | Hành động | Slide mới | Lý do |
|---|---|---|---|---|
| 1 | Bìa | GIỮ | 1 | Giữ nguyên bìa, tên, mã sinh viên, lớp và trường. |
| 2 | Nội dung chính | VIẾT LẠI | 2 | Năm chặng giải thích vai trò, không liệt kê nhãn phân công. |
| 3 | 1. Big Data | BỎ | — | Bỏ trang ngăn cách, dùng nhãn section trên header. |
| 4 | Big Data – khái niệm và 5V | VIẾT LẠI | 3 | Giữ định nghĩa tương đối và 5V, viết câu đầy đủ. |
| 5 | Yêu cầu và cách xử lý | VIẾT LẠI | 4–5 | Tách ứng dụng/khó khăn và batch/stream thành hai thông điệp. |
| 6 | Hệ sinh thái – vì sao cần Spark? | VIẾT LẠI | 6 | Giữ bảng vai trò và dẫn tự nhiên sang nhu cầu Spark. |
| 7 | 2A. Spark – nền tảng và thực thi | BỎ | — | Bỏ trang ngăn cách và tên khối nội bộ. |
| 8 | Spark – bộ máy tính toán phân tán | VIẾT LẠI | 7 | Xếp tầng Core/thư viện, thêm API, lịch sử và DAG. |
| 9 | Kiến trúc – phân công và cấp tài nguyên | VIẾT LẠI | 8 | Giữ sơ đồ điều phối/tính toán, giải thích local khác cluster. |
| 10 | PySpark – cài đặt và kiểm tra chạy | VIẾT LẠI | 9 | Một đoạn mã bốn dòng và hai lỗi môi trường thường gặp. |
| 11 | RDD – tập dữ liệu phân tán | VIẾT LẠI | 10 | Dùng cặp Country/Amount xuyên suốt, hai partition và tổng 80/30. |
| 12 | Thực thi – từ kế hoạch đến tác vụ | VIẾT LẠI | 11 | Shuffle Country nối hai stage của cùng ví dụ bán hàng. |
| 13 | 2B. Spark – dữ liệu và thư viện | BỎ | — | Bỏ trang ngăn cách, chỉ giữ một section Apache Spark. |
| 14 | DataFrame/SQL – bảng và truy vấn | VIẾT LẠI | 12 | Có đủ bảng ba dòng và hai cách viết cho tổng 80/30. |
| 15 | Schema và Catalyst – tối ưu truy vấn | VIẾT LẠI | 14 | Đặt sau nguồn dữ liệu; biểu đạt tối ưu và AQE khi chạy. |
| 16 | Nguồn dữ liệu – đọc thành DataFrame | VIẾT LẠI | 13 | CSV/JSON/Parquet/JDBC/Hive theo đặc điểm và cách dùng. |
| 17 | Streaming – xử lý luồng | VIẾT LẠI | 15 | Cửa sổ phút dùng ngữ cảnh đơn bán hàng mới. |
| 18 | MLlib – quy trình học máy | VIẾT LẠI | 16 | Bỏ điểm thư rác 0,224/0,012; giữ Naïve Bayes trong nhóm phân loại. |
| 19 | GraphX – phân tích quan hệ dạng đồ thị | VIẾT LẠI | 17 | Giữ đồ thị và phép tính, nêu là hướng mở rộng ngoài PySpark. |
| 20 | Bản đồ pipeline | VIẾT LẠI | 18 | Dùng sơ đồ xếp tầng để phân biệt thành phần đã dùng/chưa dùng. |
| 21 | 3. Ứng dụng thực tế | BỎ | — | Bỏ trang ngăn cách ứng dụng. |
| 22 | Northwind – dữ liệu đầu vào | VIẾT LẠI | 20–22 | Mục tiêu/dữ liệu, kiểm tra và tổng hợp theo mục 2.6.5.1–2.6.5.3. |
| 23 | Ghép bảng – dùng giá bán lịch sử | VIẾT LẠI | 21–22 | Công thức giá bán theo dòng; chuyển ví dụ 10450 sang ghi chú vì không thuộc mục 2.6. |
| 24 | Tổng hợp – quan sát kế hoạch Spark | VIẾT LẠI | 22, 24 | Lọc/tổng hợp và quan sát thực thi tách theo 2.6.5.3, 2.6.5.5. |
| 25 | Demo – từ bộ lọc đến báo cáo | BỎ | 25 (thay bằng hướng dẫn) | Ngừng biên dịch ảnh; để TODO-DEMO và hướng dẫn demo trực tiếp. |
| 26 | Kết quả – doanh thu và phân bố | VIẾT LẠI | 23 | Giữ đủ KPI và nhận xét, theo mục 2.6.5.4; biểu đồ xem trong demo. |
| 27 | Kiểm chứng kết quả | VIẾT LẠI | 25 | Giữ căn cứ đối chiếu; bỏ mẫu doanh thu 53 khỏi slide. |
| 28 | 4. Hadoop và tổng kết | BỎ | — | Bỏ trang ngăn cách Hadoop/tổng kết. |
| 29 | Hadoop – hạ tầng bổ trợ cho Spark | VIẾT LẠI | 26 | Giải thích vì sao so sánh và vai trò bổ trợ. |
| 30 | Spark và MapReduce | VIẾT LẠI | 27–28 | Thêm hai sơ đồ chạy cùng bài toán trước bảng tiêu chí. |
| 31 | Chọn công cụ theo tác vụ | GỘP | 26–28 | Tích hợp lựa chọn vào lý do, sơ đồ và bảng so sánh. |
| 32 | Ưu điểm và rủi ro | VIẾT LẠI | 29 | Nêu hậu quả của bốn rủi ro và phạm vi bằng chứng. |
| 33 | Kết luận – từ kiến thức đến kiểm chứng | VIẾT LẠI | 30 | Ba kết luận nối với hướng thử nghiệm tiếp theo. |
| 34 | Tài liệu tham khảo | GỘP | 31 | Gộp nguồn tham khảo vào trang cảm ơn. |
| 35 | Cảm ơn | GỘP | 31 | Gộp lời cảm ơn và tham khảo để giữ 31 trang. |

## Cấu trúc và thời lượng bản mới

| Nội dung | Trang | Số slide |
|---|---|---:|
| Bìa, nội dung chính | 1–2 | 2 |
| Big Data | 3–6 | 4 |
| Apache Spark | 7–18 | 12 |
| Ứng dụng thực tế | 19–24 | 6 |
| Demo | 25 | 1 |
| Hadoop và tổng kết | 26–30 | 5 |
| Cảm ơn kèm tham khảo | 31 | 1 |

Bài dự kiến 13 phút 05 giây phần trình bày, cộng 45 giây demo thành **13 phút 50 giây**. Phân công và điểm bàn giao chỉ ghi trong `NOTES_THUYET_TRINH.md`; chưa tập dượt thực tế.

## Quyết định biên tập

- Năm section, không có ngăn cách: Big Data, Apache Spark, Ứng dụng thực tế, Demo, Hadoop và tổng kết. Demo được đánh dấu ở slide 25; Hadoop và tổng kết ở slide 26–31. Mục lục và header khớp năm phần này.
- Giữ bố cục và sơ đồ Spark đã có, mỗi slide tối đa ba câu bên phải. Theo yêu cầu mới, bỏ toàn bộ câu chốt riêng ở đáy slide, gồm các dòng SparkTakeaway và phần chữ sau vfill. Giữ nội dung chính, bảng, sơ đồ và footer số trang. Slide 12–18 đã sửa câu chữ theo một mạch xử lý bảng → nguồn/schema → tối ưu → thư viện mở rộng → ứng dụng.
- Bảng France/Germany là **minh họa**, giữ đúng 3 dòng: (2,20,40), (4,10,40), (3,10,30). RDD, shuffle, DataFrame/SQL và explain cùng cộng Amount theo Country, kết quả 80/30.
- Ở MLlib, giữ bảng thuật toán và ứng dụng; ba câu bên phải giải thích vai trò, quy trình và API chính. Chi tiết tách tập học/đánh giá nằm trong ghi chú, không ép slide thành danh sách thao tác.
- GraphX dùng cách ghi **API Scala trên JVM**, không mô tả là API PySpark hoặc một API Java độc lập. Tài liệu chính thức trình bày GraphX qua Scala; Java là nền máy ảo. Giữ đồ thị A/B/C, bỏ chuỗi vector cập nhật Pregel khỏi slide để tránh sa vào mô phỏng thuật toán.
- Mọi ảnh demo vẫn còn nguyên byte trong repo, nhưng không được nhúng vào bản mới. Hai frame ảnh nằm trong comment với `TODO-DEMO`; không tính vào tổng trang.
- Toàn bộ số Northwind được giữ nguyên, không làm tròn thêm. Doanh thu France vẫn **45.263,3825**, toàn bộ **1.265.793,0395**; các giá trị khác theo đúng bản gốc.
- **Doanh thu 53 đã bỏ khỏi slide** vì không có fixture để tự kiểm tra. Không đưa câu nói thiếu mẫu lên slide. Nguồn v35 vẫn được giữ trong archive; cần dữ liệu thử nếu muốn khôi phục phép tính này.
- **Hai điểm thư rác 0,224/0,012 đã bỏ** theo yêu cầu, không dùng ví dụ email trong bài bán hàng. Naïve Bayes vẫn xuất hiện như một thuật toán phân loại của MLlib.

## Phạm vi kiểm chứng

Phiên chỉnh slide không chạy lại ứng dụng Spark/Streamlit vì mã và dữ liệu đầu vào không nằm trong repo. Đã đọc `CSDL_BaoCao (1).pdf`, mục 2.6.5 (trang PDF 36–40), để đối chiếu phần ứng dụng. Các chứng cứ kiểm tra toàn bộ Northwind là nội dung đã ghi trong báo cáo; số liệu tháng, Top và ví dụ đơn được tính lại từ tài nguyên có sẵn. Không suy ra mức tăng tốc hay khả năng chạy cluster từ mẫu local. Báo cáo có ghi fixture 53 nhưng thiếu đầu vào để tính lại nên vẫn bỏ số này trên slide.

Kiểm tra tĩnh dùng `python3 scripts/verify_deck.py`: 31 frame, năm section, không ngăn cách/nhãn phân công/thanh tiến trình, không ảnh đang biên dịch, 12 layout Spark nhất quán, tối đa 60 từ chữ, tối đa bốn gạch đầu dòng và 14 từ/gạch. Bảng, mã và chữ trong sơ đồ được loại khỏi đếm đúng theo yêu cầu. Các bản `.orig.tex`, `main.v35.tex` và archive không tham gia grep bản biên dịch hiện tại.

## Nguồn học thuật

Các nguồn theo từng slide nằm trong ghi chú. Nguồn chính thức đã đối chiếu: [Spark 3.5.8](https://spark.apache.org/docs/3.5.8/), [kiến trúc](https://spark.apache.org/docs/3.5.8/cluster-overview.html), [RDD](https://spark.apache.org/docs/3.5.8/rdd-programming-guide.html), [SQL/AQE](https://spark.apache.org/docs/3.5.8/sql-performance-tuning.html), [Structured Streaming](https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html), [MLlib](https://spark.apache.org/docs/3.5.8/ml-guide.html), [GraphX](https://spark.apache.org/docs/3.5.8/graphx-programming-guide.html), [Hadoop](https://hadoop.apache.org/docs/r3.4.0/).

## Kiểm tra cuối và cảnh báo

Kết quả kiểm tra tĩnh: `tmp/static-check.txt`, `tmp/word-counts.json`. Bản render và báo cáo kiểm tra PDF: `tmp/redesign31/review/`. Log biên dịch: `Slide_Apache_Spark_Beamer_Overleaf/build/main.log`, `build/main.compiler.txt`.

Đã biên dịch thành công cả `main.pdf` (31 trang) và `application.pdf` (7 trang) bằng `build.sh`. Không có lỗi, Overfull/Underfull box, ký tự thiếu hay LaTeX Warning. Đã render và xem đủ 31 trang, kiểm tra lại từng trang có sửa; không thấy chữ/sơ đồ tràn, nhãn chồng hoặc mũi tên đè chữ.

Kiểm tra tự động cuối đạt: bìa giống hệt v35 theo pixel; footer khớp n/31; không ảnh nhúng; ảnh và dữ liệu gốc không đổi; ví dụ France/Germany đúng 80/30; tổng tháng bằng 45.263,3825; phép tính đơn 10450 trong ghi chú đúng 425,12. Không frame nào vượt 60 từ chữ. Các kiểm tra này không thay thế việc chạy lại ứng dụng đầy đủ.

Giữ font gốc nên xdvipdfmx còn duy nhất thông báo Type 1 `seac` (obsolete endchar). Đây là thông báo đã có trong v35; tiếng Việt và bố cục PDF đã được kiểm tra, không có ký tự thiếu.

Bản trước lần sửa câu chữ này được lưu ở `archive/before-2b-refine-20261128/`; các bản sao v35 và `.orig.tex` không thay đổi.

Lần sửa mới nhất: xóa các câu chốt riêng cuối slide trên toàn bộ bài, kể cả dòng định nghĩa DAG, ghi chú local[4] và câu dẫn sang Spark. Nội dung giải thích vẫn có trong `NOTES_THUYET_TRINH.md`; không thay số liệu trong bảng hoặc tổng số 31 trang. Bản trước khi xóa nằm ở `archive/before-bottom-lines-removal-20261128/`.

Cập nhật theo yêu cầu chia Spark để thuyết trình: thêm hai subsection 2.1 (slide 7–11) và 2.2 (slide 12–18), hiển thị trong mục lục và header tương ứng. Không thêm frame; các ánh xạ slide và tổng 31 trang giữ nguyên. Phân công hai người nằm trong ghi chú.

## Sửa phần ứng dụng theo toàn bộ mục 2.6 — 29/11/2026

Nguồn duy nhất được người dùng chỉ định: `CSDL_BaoCao (1).pdf` (49 trang). Đã đọc lại mục 2.6 ở trang PDF 34–40, tương ứng trang in 33–39. Bản trước mới bao phủ 2.6.5 và thiếu bốn mục ứng dụng chung; bản này bổ sung chúng, giữ tổng 31 trang.

| Slide mới | Nội dung | Mục báo cáo | Trang in / PDF |
|---|---|---|---|
| 19 | Phân tích dữ liệu lớn; học máy; thời gian thực; ứng dụng khác | 2.6.1–2.6.4 | 34 / 35 |
| 20 | Mục tiêu và bốn bảng Northwind | 2.6.5.1 | 35 / 36 |
| 21 | Kiểm tra dữ liệu, nối N:1 và doanh thu | 2.6.5.1–2.6.5.2 | 35–36 / 36–37 |
| 22 | Lọc, KPI, tháng, Top và đối chiếu hai API | 2.6.5.3 | 37 / 38 |
| 23 | Đọc KPI theo bộ lọc | 2.6.5.4 | 38 / 39 |
| 24 | Các nút kế hoạch và giới hạn local | 2.6.5.5 | 39 / 40 |
| 25 | Đối chiếu và demo trực tiếp | 2.6.5.3–2.6.5.5 | 37–39 / 38–40 |

Các số liệu Northwind, tháng và Top được giữ nguyên. Ví dụ đơn 10450 (396,8 + 28,32 = 425,12) không có trong mục 2.6, nên chuyển khỏi slide chính sang ghi chú để giữ khả năng truy vết; không gán ví dụ này cho báo cáo. Không khôi phục doanh thu 53 khi thiếu fixture. Không thêm ảnh hay câu chốt ở đáy slide. Hai phần Spark 2.1/2.2 giữ nguyên.

Đã biên dịch lại main (31 trang) và application (7 trang), kiểm tra tĩnh/PDF đều đạt. Đã xem đủ sáu slide ứng dụng mới và xác nhận đủ bốn nhóm 2.6.1–2.6.4; các trang ngoài 2, 19–24, 31 giống hệt bản trước theo pixel. Không có cảnh báo bố cục hoặc ký tự thiếu; còn thông báo font Type 1 seac vốn có.
