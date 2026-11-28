# Big Data với Apache Spark và ứng dụng phân tích bán hàng

Bản chỉnh sửa: **35 trang, tỷ lệ 4:3**, gồm 26 slide nội dung, 5 ngăn cách, bìa, mục lục, tham khảo và cảm ơn. Theme xanh, font VnTeX và footer tự động giữ theo nguồn gốc.

## Biên dịch một lệnh

Từ thư mục repo:

```sh
./Slide_Apache_Spark_Beamer_Overleaf/build.sh
```

Script dùng `latexmk` + `xelatex`, hoặc XeLaTeX ba lượt, hoặc Tectonic. Máy phải có một trong các trình biên dịch này; có thể đặt `TECTONIC=/duong/dan/tectonic`. Phiên kiểm tra dùng Tectonic 0.17.0 portable ở thư mục tạm, không cài TeX toàn hệ thống. Tectonic tải gói trong lần chạy đầu và dùng cache cho các lần sau.

PDF cuối: `main.pdf`; log và tệp trung gian: `build/`. Trong Overleaf, chọn **XeLaTeX**, main document **main.tex**; upload toàn bộ thư mục cùng font, ảnh và dữ liệu. Có thể chạy trực tiếp `latexmk -xelatex main.tex` nếu môi trường đã cài latexmk.

Hai entry bổ sung: `./build.sh application` tạo phần ứng dụng riêng 6 trang; `./build.sh backup` dựng 5 trang dự phòng gốc. `backup.tex` không thuộc bài chính và chưa biên tập lại nội dung. Mọi file gốc được giữ thành `*.orig.tex`.

## Phân công

| Người | Khối | Trang bài chính |
|---|---|---|
| Phạm Nhật Quang | 1. Big Data | 3–6 |
| Trần Xuân Vũ | 2A. Nền tảng và thực thi | 7–12 |
| Nguyễn Ngọc Tuấn | 2B. Dữ liệu và thư viện | 13–20 |
| Nguyễn Công Trí | 3. Ứng dụng bán hàng | 21–27 |
| Nguyễn Minh Thao | 4. Hadoop và tổng kết | 28–33 |

Tài liệu ở thư mục cha: `AUDIT.md` ánh xạ 41 frame nguồn sang bản mới, `NOTES_THUYET_TRINH.md` có lời dẫn, thời lượng và nguồn từng frame. Kiểm tra tĩnh: `python3 scripts/verify_deck.py` từ thư mục repo.

## Dữ liệu và bằng chứng

Giữ nguyên ảnh JPG, hai CSV kết quả và kế hoạch Spark. Bốn CSV Northwind đầu vào, mã ứng dụng và fixture tiny không có trong repo này. Doanh thu 53 là kết quả mẫu thử riêng trong báo cáo gốc, chưa tự tái lập; không coi là chỉ số Northwind.

Kiểm tra cuối: cộng tháng bằng Decimal, giữ ảnh/dữ liệu nguyên byte, kiểm tra font nhúng, footer/liên kết, render và xem PDF. Tectonic còn một thông báo Type 1 seac từ font VnTeX cũ; không còn cảnh báo TeX về box tràn, thiếu glyph hoặc vùng liên kết ra ngoài trang.

Bản 47 trang trước khi rút và các ghi chú cũ được lưu trong `tmp/before-35/` ở thư mục repo. Bản hiện tại vẫn giữ 11 frame kiến thức Spark, hai ảnh demo và các số liệu bán hàng chính.
