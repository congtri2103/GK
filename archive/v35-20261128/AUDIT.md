# Khảo sát và ánh xạ slide

Khảo sát hoàn tất trước khi sửa ngày 27/11/2026. Nguồn chính `Slide_Apache_Spark_Beamer_Overleaf/main.tex` có **41 frame**, tỷ lệ 4:3, cỡ nền 12 pt, font VnTeX CMSS. Theme `theme.tex` đã dùng `\inserttotalframenumber`.

Không có file `Slide_Apache_Spark_Beamer.pdf` như mô tả. `CSDL_Slide.pdf` có **36 trang**, nội dung ứng dụng khác nguồn 41 frame. Vì vậy số cũ dưới đây là số frame của nguồn LaTeX, không phải số trang PDF 36 trang. Đã đọc toàn bộ nguồn, trích nội dung PDF tham chiếu và báo cáo `CSDL_BaoCao (1).pdf`.

## Cấu trúc và biên dịch gốc

- `main.tex` → `unicode-vn.tex`, `theme.tex`, `sections/00_mo_dau.tex`, `01_big_data.tex`, `02_spark.tex`, `03_ung_dung.tex` → `application_layout.tex`, `application_frames.tex`, `03_so_sanh.tex`, `04_tong_ket.tex`.
- Hai entry riêng: `application.tex` (11 frame ứng dụng gốc), `backup.tex` (5 frame dự phòng). Không có `.bib`; tài liệu tham khảo viết trực tiếp.
- Hai ảnh JPG: dashboard và Spark UI; dữ liệu minh họa `monthly.csv`, `top_products.csv`; bằng chứng kế hoạch `formatted_plan.txt`.
- Font cục bộ: `sparkvnss17.tfm`, `sparkvnss17.pfb`; bảng ánh xạ tiếng Việt `unicode-vn.tex`.
- Cấu hình gốc `.latexmkrc`: XeLaTeX (`latexmk -xelatex main.tex`). Máy ban đầu chưa có `xelatex`/`latexmk`; lần gọi thử trả mã 127. Chuẩn bị Tectonic portable (engine XeTeX) để kiểm tra đúng nguồn và font, không thay font.
- Mọi `.tex` ban đầu được sao lưu nguyên byte thành `*.orig.tex`; bản dựng gốc tách ở `tmp/original/source`.

## Điều chỉnh theo yêu cầu mới

Yêu cầu tiếp theo: **30–35 slide tính toàn bộ bài**. Bản hiện tại chọn **35 trang tổng**, thay chỉ tiêu 38–44 slide nội dung ban đầu: 26 frame nội dung + 5 ngăn cách + bìa, mục lục, tham khảo, cảm ơn. Đã bỏ tên người trình bày trên slide ngăn cách; danh sách thành viên vẫn ở bìa.

Bản 47 trang trước khi rút được giữ tại `tmp/before-35/source/main.pdf` cùng nguồn và tài liệu trước sửa. Các bản gốc 41 frame `*.orig.tex` vẫn nguyên byte.

## Ánh xạ 41 frame cũ → bản mới 35 trang

| Slide cũ | Tiêu đề | Hành động | Lý do | Vị trí mới |
|---|---|---|---|---|
| 1 | Bìa | GIỮ | Giữ nhóm, lớp, trường và theme. | 1 |
| 2 | Nội dung chính | VIẾT LẠI | Cập nhật năm khối thuyết trình. | 2 |
| 3 | Nội dung chính | VIẾT LẠI | Mục lục phần; không hiện tên người trình bày. | 3 |
| 4 | Big Data và đặc trưng 5V | GỘP | Gộp định nghĩa và 5V trong một frame. | 4 |
| 5 | Khó khăn khi xử lý dữ liệu lớn | GỘP | Gộp yêu cầu tài nguyên, chất lượng vào mạch xử lý. | 5 |
| 6 | Ứng dụng của Big Data | GỘP | Gắn ứng dụng với batch/stream; chi tiết trong ghi chú. | 5 |
| 7 | Các phương pháp xử lý | GỘP | Gộp batch/stream với ứng dụng; chuyển quy trình ML sang MLlib. | 5; 18 |
| 8 | Naïve Bayes | GỘP | Gộp vào MLlib; giữ điểm và bổ sung phép tính. | 18 |
| 9 | Các công cụ và vai trò | GỘP | Bảng công cụ và cầu nối vì sao cần Spark. | 6 |
| 10 | Nội dung chính | VIẾT LẠI | Tách hai khối 2A và 2B, có tên riêng. | 7; 13 |
| 11 | Tổng quan Apache Spark | VIẾT LẠI | Một frame định nghĩa–cơ chế–ví dụ–pipeline. | 8 |
| 12 | Khó khăn và giải pháp lựa chọn | GỘP | Chuyển cầu nối và kiểm tra dữ liệu vào đúng ngữ cảnh. | 6; 22; 27 |
| 13 | Kiến trúc Apache Spark | VIẾT LẠI | Bổ sung định nghĩa, ví dụ và pipeline. | 9 |
| 14 | RDD và phân vùng | VIẾT LẠI | Một dạng chính, đủ lineage/cache/checkpoint. | 11 |
| 15 | Từ kế hoạch đến thực thi | VIẾT LẠI | DAG và job/stage/task trên một sơ đồ. | 12 |
| 16 | DataFrame và Spark SQL | VIẾT LẠI | Thêm bảng nguồn tự chứa cho tổng 80/30. | 14 |
| 17 | Schema và kế hoạch truy vấn | VIẾT LẠI | Schema → Catalyst → vật lý → AQE. | 15 |
| 18 | Spark Streaming | VIẾT LẠI | Phân biệt API cũ và Structured Streaming. | 17 |
| 19 | Spark MLlib | GỘP | Gộp quy trình ML và Naïve Bayes. | 18 |
| 20 | Spark GraphX | VIẾT LẠI | Giữ đồ thị, ví dụ đường đi và API Scala. | 19 |
| 21 | Nguồn dữ liệu | CHUYỂN | Đặt sau schema; phân biệt năm nguồn chính. | 16 |
| 22 | Triển khai PySpark | CHUYỂN | Đặt trước RDD; thêm mã khởi tạo, phép kiểm tra. | 10 |
| 23 | Nội dung chính | VIẾT LẠI | Mục lục demo; không hiện tên người trình bày. | 21 |
| 24 | Dữ liệu bán hàng Northwind | GỘP | Gộp bài toán, nguồn và chuẩn hóa. | 22 |
| 25 | Đơn hàng minh họa | GỘP | Gộp đơn minh họa với phép ghép và công thức. | 23 |
| 26 | Yêu cầu báo cáo bán hàng | GỘP | Bộ lọc và đầu ra chung frame dữ liệu. | 22 |
| 27 | 1. Chuẩn bị dữ liệu đầu vào | GỘP | Rút kiểm tra nguồn về hai dòng; chi tiết trong ghi chú. | 22 |
| 28 | 2. Ghép dữ liệu và tính doanh thu | GỘP | Giữ N:1, giá lịch sử và mọi số đơn 10450. | 23 |
| 29 | 3. Tổng hợp theo phạm vi chọn | GỘP | Gắn tổng hợp, đếm phân biệt và quan sát plan. | 24 |
| 30 | Spark trong quy trình triển khai | GỘP | Gộp bảng toán tử với ảnh Spark UI. | 24 |
| 31 | 4. Demo ứng dụng bán hàng | GIỮ | Giữ ảnh dashboard nguyên gốc. | 25 |
| 32 | Kết quả phân tích bán hàng | GỘP | Gộp KPI, biểu đồ tháng và sản phẩm nổi bật. | 26 |
| 33 | 5. Nghiệm thu giải pháp | GỘP | Giữ kiểm chứng, mẫu 53 và phạm vi local. | 27 |
| 34 | Lợi ích và sản phẩm bàn giao | GỘP | Gộp đầu ra vào kiểm chứng và kết luận. | 27; 33 |
| 35 | Nội dung chính | VIẾT LẠI | Gộp Hadoop và tổng kết vào một khối. | 28 |
| 36 | Spark và Hadoop MapReduce | VIẾT LẠI | Nền tảng, bảng so sánh, lựa chọn và cache. | 29–31 |
| 37 | Nội dung chính | GỘP | Không tạo mục Tổng kết độc lập. | 28 |
| 38 | Ưu điểm và giới hạn | VIẾT LẠI | Rủi ro và phạm vi mẫu local. | 32 |
| 39 | Kết luận | VIẾT LẠI | Ba kết luận, hướng phát triển cụ thể. | 33 |
| 40 | Tài liệu tham khảo | VIẾT LẠI | Cập nhật nguồn chính thức, liên kết bấm được. | 34 |
| 41 | Cảm ơn | GIỮ | Giữ lời cảm ơn. | 35 |

## Phân bổ bản 35 trang

| Người | Phần | Trang | Nội dung | Ngăn cách | Thời lượng dự kiến |
|---|---|---|---:|---:|---|
| Phạm Nhật Quang | 1. Big Data | 3–6 | 3 | 1 | 4 phút 10 giây |
| Trần Xuân Vũ | 2A. Nền tảng và thực thi | 7–12 | 5 | 1 | 4 phút 35 giây |
| Nguyễn Ngọc Tuấn | 2B. Dữ liệu và thư viện | 13–20 | 7 | 1 | 4 phút 29 giây |
| Nguyễn Công Trí | 3. Ứng dụng bán hàng | 21–27 | 6 | 1 | 4 phút 30 giây |
| Nguyễn Minh Thao | 4. Hadoop và tổng kết | 28–33 | 5 | 1 | 4 phút 20 giây |

Bìa/mục lục: trang 1–2; tham khảo/cảm ơn: trang 34–35. Cộng thời gian phụ: 22 phút 59 giây; đây là kế hoạch, chưa tập dượt. Các lời dẫn đã cập nhật theo 35 trang trong `NOTES_THUYET_TRINH.md`.

## Những phần được gộp

- Big Data còn 3 frame nội dung: định nghĩa + 5V; khó khăn + ứng dụng + batch/stream; công cụ + vì sao Spark.
- Giữ riêng toàn bộ **11 frame kiến thức Spark**, đúng thứ tự, ví dụ và dòng “Trong pipeline”; bản đồ pipeline ở trang 20.
- Northwind còn 6 frame: dữ liệu/chuẩn hóa; ghép/đơn 10450; tổng hợp/plan/Spark UI; giao diện; kết quả; kiểm chứng.
- Hadoop/tổng kết còn 5 frame: hạ tầng; bảng so sánh; lựa chọn/cache; rủi ro; kết luận.
- Chi tiết giải thích và các ca lỗi được chuyển vào ghi chú, không thu nhỏ font chữ để ép số trang.

## Kiểm tra bản hiện tại

- [x] `./Slide_Apache_Spark_Beamer_Overleaf/build.sh` tạo `main.pdf` **35 trang, 4:3**, footer tự động `n/35` (bìa giữ plain).
- [x] 5 section và 5 ngăn cách, không hiện tên người trình bày sau bìa; 2A/2B tách rõ; Hadoop và tổng kết chung một khối.
- [x] 11 kiến thức con Spark giữ đúng một frame/kiến thức, có định nghĩa, một dạng cơ chế, ví dụ và dòng nối pipeline.
- [x] Các frame 2A/2B/ứng dụng có thanh tiến trình; mục lục và sơ đồ ngăn cách lấy đúng năm phần.
- [x] Chữ chính không quá 60 từ/frame; tối đa 4 gạch đầu dòng, mỗi gạch tối đa 12 từ. Bộ đếm giữ chữ trong bảng, loại trừ TikZ, mã và công thức; các bản gốc lưu riêng không tham gia kiểm tra nội dung hiện tại.
- [x] Font, bảng màu và theme gốc giữ nguyên; không giảm cỡ chữ. Khoảng cách và kích thước hình/biểu đồ được điều chỉnh cho bản rút gọn.
- [x] Hai JPEG và toàn bộ tệp dữ liệu giữ nguyên byte; cả dashboard và Spark UI vẫn xuất hiện trong bài.
- [x] Giữ đủ 91/830/2.155/77; 45.263,3825 và hiển thị 45.263,38; 39/9/1.807; 1.265.793,0395/830/89/51.317; 7.365,36; Carnarvon Tigers 7.456,25, lượng 128; các số đơn 10450; mẫu 53.
- [x] Phép cộng Decimal: 12 tháng = 45.263,3825; tháng 12 cao nhất; đơn 10450 = 396,8 + 28,32 = 425,12. Hai điểm Naïve Bayes 0,224/0,012 giữ kèm phép tính.
- [x] Bản PDF được render và kiểm tra bố cục; không lỗi LaTeX, box tràn, thiếu glyph hay liên kết ngoài trang.

## Phạm vi bằng chứng và điểm còn cần xác nhận

- Repo không có bốn CSV Northwind đầu vào, mã ứng dụng hay fixture tiny; không tuyên bố chạy lại toàn bộ Spark/giao diện/KPI. Số liệu giữ theo nguồn gốc; phiên chỉnh slide chỉ tự tính lại được các phép toán hiển thị và tổng tháng.
- **Mẫu tiny:** báo cáo gốc Bảng 2.9, trang in 36, ghi 3 chi tiết/2 đơn/doanh thu 53; chưa có dữ liệu để tính lại 53. Slide và ghi chú nói rõ đây là mẫu thử riêng.
- `Slide_Apache_Spark_Beamer.pdf` không tồn tại trong repo ban đầu; `CSDL_Slide.pdf` có 36 trang. Mốc ánh xạ là **nguồn gốc 41 frame**; bản 36 trang dùng để đối chiếu hiển thị và báo cáo gốc để đối chiếu bằng chứng.

## Biên dịch gốc và cảnh báo cuối

Bản gốc đã dựng bằng Tectonic 0.17.0 (engine XeTeX), PDF 41 trang tại `tmp/original/source/main.pdf`, log cùng thư mục. Không có box tràn ở bản gốc; có cảnh báo nullfont từ PGF mask cũ, annotation điều hướng chạm biên và Type 1 seac. Lỗi tương thích PGF và vị trí điều hướng đã sửa, giữ nguyên font và bóng block.

Bản hiện tại không còn lỗi LaTeX/Overfull/Underfull/Missing character. Còn một thông báo của xdvipdfmx về toán tử Type 1 seac cũ (`Obsolete four arguments of "endchar" ...`); font nhúng đầy đủ, tiếng Việt hiển thị đúng.

Log: `Slide_Apache_Spark_Beamer_Overleaf/build/main.log`, `build/main.compiler.txt`. Kiểm tra tĩnh: `python3 scripts/verify_deck.py`; số chữ: `tmp/word-counts.json`. Chi tiết render/kiểm tra PDF: `tmp/review-35/`.

## Cập nhật bìa và mục lục theo ảnh cung cấp

Đã xóa dòng “Mạch chính: dữ liệu → xử lý → báo cáo → đánh giá” tại trang 2. Bìa giữ 5 thành viên và điền đủ mã sinh viên theo ảnh: Phạm Nhật Quang 23001920; Trần Xuân Vũ 23001957; Nguyễn Ngọc Tuấn 23001948; Nguyễn Công Trí 23001945; Nguyễn Minh Thao 23001936. Bài vẫn 35 trang.

## Rà soát sơ đồ trong bản 35 trang

Đã đối chiếu nguồn TikZ với bản PDF render và tài liệu Spark 3.5.8. Trước sửa lưu tại `tmp/diagram-audit/before/`; sau sửa vẫn 35 trang, giữ mã sinh viên và không khôi phục dòng “Mạch chính”.

| Trang | Sơ đồ/biểu đồ | Kết quả rà soát |
|---|---|---|
| 3, 7, 13, 21, 28 | Mục lục năm phần | Bổ sung cạnh 2B → Ứng dụng qua khoảng trống giữa hai hàng; chuỗi đã liên tục. |
| 7–27 | Thanh pipeline | Đủ năm nhãn, tô sáng bước; nhãn và hình nằm trong trang. |
| 4 | 5V | Không phát hiện lỗi nhãn hoặc chồng lấn; không dùng mũi tên hàm ý quan hệ nhân quả. |
| 8 | Spark Core và thư viện | Các đường nối thể hiện lớp thư viện trên Core; không phát hiện lỗi. |
| 9 | Kiến trúc | Ghi rõ yêu cầu tài nguyên; tách đọc/ghi lưu trữ bằng đường nét đứt hai chiều; giữ điều phối Driver → Executor. |
| 12 | Job, stage, task | Hai stage cùng thể hiện task/partition; ranh giới shuffle rõ, nhãn không đè cạnh. |
| 15 | Schema, Catalyst, AQE | Schema chỉ mô tả cột/kiểu/null; Catalyst phân giải/tối ưu; thêm phản hồi AQE điều chỉnh kế hoạch khi chạy. |
| 18 | MLlib | Tách tập trước huấn luyện; chuỗi đặc trưng → mô hình → đánh giá hợp lý, không phát hiện lỗi hình học. |
| 19 | GraphX | Hướng A→B, B→C, A→C và trọng số 1/2/5 đúng; đường A→B→C = 3 < 5, khớp dãy khoảng cách. |
| 20 | Pipeline tổng | Sửa thứ tự thành DataFrame/SQL → Catalyst → kế hoạch → thực thi; đặt AQE tại thực thi, giữ MLlib/GraphX là hướng mở rộng. |
| 26 | Biểu đồ doanh thu | Trục tháng 1–12, dữ liệu tháng và điểm cao nhất tháng 12 khớp CSV; không thay số liệu. |

Nguồn kỹ thuật đã đối chiếu:

- [Spark cluster overview](https://spark.apache.org/docs/3.5.8/cluster-overview.html).
- [RDD programming guide](https://spark.apache.org/docs/3.5.8/rdd-programming-guide.html).
- [SQL/DataFrame guide](https://spark.apache.org/docs/3.5.8/sql-programming-guide.html).
- [AQE/performance tuning](https://spark.apache.org/docs/3.5.8/sql-performance-tuning.html).
- [GraphX programming guide](https://spark.apache.org/docs/3.5.8/graphx-programming-guide.html).

Kiểm tra cuối: biên dịch, rà box tràn/thiếu ký tự, render các sơ đồ, kiểm tra tọa độ chữ/liên kết, footer 35 trang và bộ đếm chữ chính. Không thay đổi ảnh, dữ liệu, tổng trang hoặc cỡ chữ.
