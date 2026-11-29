# AUDIT – bản 32 trang: ứng dụng chung và Demo tách riêng

Cập nhật ngày 29/11/2026 theo góp ý: thay toàn bộ minh họa bán hàng ở phần 3 bằng bốn ứng dụng chung trong báo cáo; đưa Northwind sang phần 4 Demo. Nguồn chỉ định là CSDL_BaoCao (1).pdf, mục 2.6. Các bản cũ được lưu trong lịch sử Git và archive.

## Khảo sát, biên dịch và sao lưu

- Entry chính: Slide_Apache_Spark_Beamer_Overleaf/main.tex; dùng theme.tex, unicode-vn.tex, các section và font VnTeX. Không có bib riêng.
- Lệnh một bước: ./Slide_Apache_Spark_Beamer_Overleaf/build.sh. Hỗ trợ XeLaTeX/latexmk hoặc Tectonic; môi trường kiểm tra dùng Tectonic 0.17.0.
- Bản v35 đầy đủ nằm trong archive/v35-20261128; main.v35.tex và các file .orig.tex được giữ nguyên. Bản 31 trang trước lần sửa này là commit 8792f4d.
- Giữ bìa, tên/mã sinh viên, font, bảng màu, tỉ lệ 4:3 và footer tự động. Không có tên người trình bày ngoài bìa hoặc trang ngăn cách.
- Hai ảnh JPEG, monthly.csv, top_products.csv và formatted_plan.txt không thay đổi. Repo không có bốn CSV Northwind đầu vào, mã ứng dụng hoặc fixture tiny.

## Ánh xạ slide v35 sang bản hiện tại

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
| 22 | Northwind – dữ liệu đầu vào | VIẾT LẠI | 23–24 | Chuyển dữ liệu và quy trình Northwind sang Demo. |
| 23 | Ghép bảng – dùng giá bán lịch sử | VIẾT LẠI | 24 | Công thức giá bán theo dòng ở Demo; ví dụ 10450 trong ghi chú. |
| 24 | Tổng hợp – quan sát kế hoạch Spark | GỘP | 24, 26 | Quy trình và cách quan sát kế hoạch thuộc Demo. |
| 25 | Demo – từ bộ lọc đến báo cáo | VIẾT LẠI | 26 | Demo trực tiếp riêng; giữ ảnh gốc nhưng chưa nhúng. |
| 26 | Kết quả – doanh thu và phân bố | VIẾT LẠI | 25 | Giữ KPI và các số liệu bán hàng trong Demo. |
| 27 | Kiểm chứng kết quả | GỘP | 26 | Đối chiếu hai API, Decimal và Parquet; bỏ số 53. |
| 28 | 4. Hadoop và tổng kết | BỎ | — | Bỏ trang ngăn cách Hadoop/tổng kết. |
| 29 | Hadoop – hạ tầng bổ trợ cho Spark | VIẾT LẠI | 27 | Vai trò bổ trợ Hadoop/Spark. |
| 30 | Spark và MapReduce | VIẾT LẠI | 28–29 | Sơ đồ thực thi và bảng chọn công cụ. |
| 31 | Chọn công cụ theo tác vụ | GỘP | 27–29 | Tích hợp lựa chọn công cụ vào phần so sánh. |
| 32 | Ưu điểm và rủi ro | VIẾT LẠI | 30 | Rủi ro và phạm vi local. |
| 33 | Kết luận – từ kiến thức đến kiểm chứng | VIẾT LẠI | 31 | Kết luận và hướng phát triển. |
| 34 | Tài liệu tham khảo | GỘP | 32 | Tham khảo ở trang cảm ơn. |
| 35 | Cảm ơn | GỘP | 32 | Gộp cảm ơn và tham khảo. |

Bốn slide 19–22 là nội dung mới từ mục 2.6.1–2.6.4, không có tương ứng trực tiếp trong bản v35.

## Cấu trúc và thời lượng

| Nội dung | Slide | Số trang |
|---|---|---:|
| Bìa, nội dung chính | 1–2 | 2 |
| Big Data | 3–6 | 4 |
| Spark 2.1 / 2.2 | 7–11 / 12–18 | 12 |
| Ứng dụng của Spark | 19–22 | 4 |
| Demo Northwind | 23–26 | 4 |
| Hadoop và tổng kết | 27–31 | 5 |
| Cảm ơn, tham khảo | 32 | 1 |

Dự kiến 13 phút 20 giây nói và tối đa 45 giây demo, tổng **14 phút 05 giây**, chưa tập dượt. Phân công hai người trình bày Spark nằm trong NOTES_THUYET_TRINH.md; hai khối 2.1/2.2 vẫn rõ trên mục lục và header.

## Đối chiếu báo cáo và ranh giới nội dung

| Phần | Slide | Mục báo cáo | Trang in / PDF |
|---|---|---|---|
| Phân tích dữ liệu lớn | 19 | 2.6.1 | 34 / 35 |
| Học máy | 20 | 2.6.2 | 34 / 35 |
| Xử lý thời gian thực | 21 | 2.6.3 | 34 / 35 |
| Ứng dụng khác | 22 | 2.6.4 | 34 / 35 |
| Demo: dữ liệu, xử lý, kết quả và kiểm chứng | 23–26 | 2.6.5 | 35–39 / 36–40 |

Phần 3 không có Northwind, bộ lọc France, KPI hoặc quy trình bán hàng của nhóm. Toàn bộ minh họa đó thuộc phần 4 Demo, với nguồn riêng sections/demo_frames.tex và wrapper sections/04_demo.tex. sections/application_frames.tex chỉ còn bốn ứng dụng chung. Hai PDF độc lập application.pdf và demo.pdf lần lượt chứa bốn slide của mỗi phần.

Demo rút gọn các chi tiết tổng hợp/kế hoạch vào lời nói và bảng đối chiếu; giữ công thức, bốn bảng, mọi KPI, tháng 12 và Carnarvon Tigers. Không thay giá trị hoặc làm tròn thêm. Ví dụ cũ đơn 10450 (396,8 + 28,32 = 425,12) vẫn ở ghi chú, không gán cho mục 2.6. Doanh thu 53 không được khôi phục vì thiếu fixture. Hai điểm thư rác 0,224/0,012 tiếp tục bỏ; Naïve Bayes vẫn ở MLlib.

## Quy tắc trình bày và tài nguyên

- Năm phần chính, Spark có hai subsection; không thêm trang ngăn cách hoặc câu chốt riêng cuối slide.
- Bảng France/Germany của phần kiến thức giữ đúng kết quả 80/30; không đồng nhất ví dụ này với giao dịch Northwind.
- Giữ font/cỡ chữ chung; riêng slide 30 theo ảnh mới: nền trắng/chữ đen như slide 29, hai cột cân, tiêu đề 17 pt nét thường trên nền xanh, nội dung 12 pt. Giới hạn thông thường 60 từ/frame; slide 30–31 có ngoại lệ tối đa 130 từ để giữ đủ nội dung người dùng cung cấp; riêng các gạch đầu dòng kết luận slide 31 theo đúng câu trong ảnh. Bảng, sơ đồ và mã không tính vào chữ.
- Ảnh demo gốc vẫn còn nguyên byte, chưa nhúng. Các frame chờ ảnh ở demo_frames.tex được comment với TODO-DEMO.
- GraphX dùng Scala; Streaming, MLlib và GraphX là hướng mở rộng, không phải thư viện đã triển khai trong demo.

## Kiểm chứng và giới hạn

Chỉnh slide không chạy lại Spark/Streamlit do repo thiếu mã và dữ liệu đầu vào. Các kết quả toàn bộ Northwind là bằng chứng đã ghi trong báo cáo; số liệu tháng/Top được đối chiếu với CSV, không suy ra tăng tốc hoặc khả năng cluster từ local.

Kiểm tra tĩnh bằng python3 scripts/verify_deck.py; kiểm tra PDF/render bằng scripts/verify_pdf.py. PDF hiện tại có 32 trang với footer n/32; bìa so theo pixel với v35, kiểm tra số liệu, tài nguyên gốc, chữ ngoài trang, ký tự thiếu và log. Ảnh rà soát ở tmp/deck-review; log ở Slide_Apache_Spark_Beamer_Overleaf/build.

Thông báo font Type 1 seac (obsolete endchar) đã có từ bản v35; không phải lỗi tiếng Việt. Đã biên dịch thành công main (32 trang), application (4 trang) và demo (4 trang). Kiểm tra tĩnh và PDF đều đạt; đã xem trực quan các slide mới, mục lục và trang cuối. Bìa và phần kiến thức Spark giữ nguyên; hai PDF riêng khớp nội dung trong main. Không có box tràn, ký tự thiếu hay LaTeX Warning.

## Cập nhật riêng slide 30 theo ảnh tham chiếu

Thay tiêu đề bằng “Hạn chế của thực nghiệm và lưu ý khi sử dụng Spark”; nền trắng, chữ đen, tiêu đề trắng trên nền xanh như slide 29; hai cột có đường kẻ xám. Trái là đã/chưa thực hiện; phải là Collect, Data Skew/Shuffle, Cache với unpersist() và phục hồi. Đã biên dịch và kiểm tra log/PDF đạt, không tràn; đối chiếu từng trang theo pixel với bản Git trước cho thấy chỉ trang 30 thay đổi. Tổng vẫn 32 trang.

Cập nhật phông nền/chữ slide 30 theo ảnh slide 29: bỏ toàn bộ nền tối, dùng font sans của bộ slide và tiêu đề nét thường. Nội dung và bố cục hai cột giữ nguyên. Đã biên dịch, kiểm tra log/PDF đạt; so pixel xác nhận 31 trang khác không thay đổi.

## Cập nhật riêng slide 31 theo ảnh tham chiếu

Đổi tiêu đề thành “Kết luận và hướng phát triển”. Khối 1 có ba ý Big Data, Apache Spark, Northwind; khối 2 có bốn hướng: dữ liệu lớn, cluster, phục hồi và Streaming/Machine Learning. Giữ nền trắng và font chung, không dùng nền tối của ảnh tham chiếu. Không đổi số trang hoặc các phần khác.

Kiểm tra cuối slide 31: đầy đủ ba kết luận và bốn hướng phát triển đúng câu trong ảnh; không tràn hoặc thiếu ký tự. So pixel với PDF trước khi sửa xác nhận chỉ trang 31 thay đổi, tổng 32 trang.

## Cập nhật riêng slide 29 theo ảnh tham chiếu

Đổi tiêu đề thành “So sánh Spark và MapReduce”; thay đủ sáu hàng theo ảnh: mô hình thực thi, dữ liệu trung gian, tính toán lặp, thư viện hỗ trợ, tài nguyên và ứng dụng phù hợp. Giữ nền trắng, chữ đen, font và màu tiêu đề chung; tổng 32 trang.

Kiểm tra cuối slide 29: bảng đủ sáu tiêu chí theo ảnh, không tràn trang hoặc thiếu ký tự. So pixel xác nhận chỉ trang 29 thay đổi; tổng vẫn 32 trang.

## Sửa mã sinh viên Trần Xuân Vũ

Theo yêu cầu trực tiếp, đổi MSSV từ 23001957 thành **23001958** trên bìa bản hiện tại. Các tệp nguồn/PDF tham chiếu và archive giữ nguyên; kiểm tra bìa cho phép đúng thay đổi trường MSSV này, vẫn kiểm tra toàn bộ bố cục còn lại.
