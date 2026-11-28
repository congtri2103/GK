# Gợi ý thuyết trình – 35 trang, 5 người

Bản rút gọn theo yêu cầu 30–35 trang tổng: 26 frame nội dung, 5 ngăn cách, bìa/mục lục/tham khảo/cảm ơn. Tên người trình bày chỉ nằm trong phân công và comment mã nguồn, không xuất hiện trên ngăn cách; bìa giữ danh sách nhóm.

| Người | Trang phụ trách | Nội dung | Ngăn cách | Thời lượng dự kiến |
|---|---|---:|---:|---|
| Phạm Nhật Quang | 3–6 | 3 | 1 | 4 phút 10 giây |
| Trần Xuân Vũ | 7–12 | 5 | 1 | 4 phút 35 giây |
| Nguyễn Ngọc Tuấn | 13–20 | 7 | 1 | 4 phút 29 giây |
| Nguyễn Công Trí | 21–27 | 6 | 1 | 4 phút 30 giây |
| Nguyễn Minh Thao | 28–33 | 5 | 1 | 4 phút 20 giây |

Tổng dự kiến **22 phút 59 giây**, đã tính 30 giây mở đầu và 25 giây tham khảo/cảm ơn; chưa tập dượt thực tế. Mỗi frame có 2–3 câu gợi ý, khối [Sources] không đọc thành lời. Repo thiếu mã ứng dụng: nếu có môi trường demo, dành khoảng 60 giây trang 25; nếu không, giải thích ảnh gốc.

## Trang 1. Bìa (15 giây)

Giới thiệu chủ đề, nhóm năm người và lớp K68A4. Nêu mục tiêu: dùng một bài toán bán hàng để nối kiến thức Spark với kết quả có thể đối chiếu.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 2. Nội dung chính (15 giây)

Giới thiệu năm khối đúng theo người trình bày, trong đó Spark được tách thành nền tảng và xử lý dữ liệu. Nhấn mạnh điểm kết thúc là đánh giá công cụ và giới hạn đã kiểm chứng.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 3. 1. Big Data (10 giây)

Phần đầu trả lời dữ liệu lớn đặt ra yêu cầu gì trước khi chọn công cụ. Sau khái niệm, đi từ khó khăn và ứng dụng tới lý do cần Spark.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 4. Big Data – khái niệm và 5V (80 giây)

Big Data được đánh giá tương đối với thời gian, chi phí và tài nguyên hiện có, không có một ngưỡng dung lượng chung cho mọi tổ chức. Giải thích lần lượt 5V là khối lượng, tốc độ, đa dạng, độ tin cậy và giá trị; nhiều dữ liệu chỉ có ích khi đáng tin và phục vụ đúng quyết định. Ví dụ bán hàng cần ghép nhiều nguồn nhưng vẫn phải giữ đúng giao dịch và chỉ số.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; `*.orig.tex`; dữ liệu và ảnh gốc trong repo.

## Trang 5. Yêu cầu và cách xử lý (80 giây)

Quy mô, tốc độ và chất lượng dữ liệu dẫn đến những yêu cầu xử lý khác nhau: bán lẻ tổng hợp doanh thu, ngân hàng cảnh báo giao dịch, y tế phân tích hồ sơ, tiếp thị số đo chuyển đổi. Batch xử lý tập hữu hạn đã chốt, còn stream tiếp nhận sự kiện liên tục; bài Northwind là xử lý lô. Khi mở rộng cần xử lý dữ liệu vượt RAM, truyền mạng, lệch tải và trễ sự kiện, đồng thời kiểm tra kiểu/khóa/giá trị, quyền truy cập và nguồn gốc.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; `*.orig.tex`; dữ liệu và ảnh gốc trong repo.

## Trang 6. Hệ sinh thái – vì sao cần Spark? (80 giây)

Phân biệt lưu trữ, hạ tầng, engine và công cụ phân tích: Cassandra/MongoDB; HDFS/YARN; Spark/Storm; RapidMiner. Bài toán bán hàng phải ghép bốn bảng rồi thay đổi bộ lọc nhiều lần, nên cần thực thi song song và có thể tái dùng kết quả trung gian. Spark cung cấp API và cơ chế thực thi để đáp ứng nhu cầu đó, nhưng lợi ích hiệu năng phải được đo trong điều kiện cụ thể.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; `*.orig.tex`; dữ liệu và ảnh gốc trong repo.
https://spark.apache.org/docs/3.5.8/

## Trang 7. 2A. Spark – nền tảng và thực thi (10 giây)

Tiếp nhận yêu cầu xử lý từ phần Big Data và giới thiệu nội dung 2A. Sau tổng quan và kiến trúc, sẽ chạy PySpark rồi giải thích RDD và thực thi.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 8. Spark – bộ máy tính toán phân tán (53 giây)

Spark Core đảm nhiệm lập lịch, bộ nhớ và tính lại dữ liệu; các thành phần SQL, Streaming, MLlib và GraphX dùng nền tảng này. PySpark là API Python; các API khác có Scala, Java, R và SQL. Ví dụ bán hàng sử dụng SQL/DataFrame, không mặc nhiên chạy đủ mọi thư viện.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Trang 9. Kiến trúc – phân công và cấp tài nguyên (53 giây)

Driver gửi yêu cầu tài nguyên tới cluster manager và điều phối task cho executor; Standalone, YARN và Kubernetes là các lựa chọn quản lý cụm. Executor chạy task và có thể giữ cache; đường nét đứt hai chiều biểu diễn đọc/ghi với hệ thống lưu trữ dùng chung. local[4] chạy trên một máy với tối đa bốn task đồng thời, không phải bốn máy.

[Sources]
https://spark.apache.org/docs/3.5.8/cluster-overview.html

## Trang 10. PySpark – cài đặt và kiểm tra chạy (53 giây)

Tạo môi trường ảo bằng python -m venv .venv, chọn đúng interpreter, cài PySpark 3.5.8 và cấu hình JDK 17/JAVA_HOME; dòng pip là lệnh shell, ba dòng sau là Python. SparkSession.builder.getOrCreate() tạo hoặc dùng lại phiên, phép đếm range(5) phải bằng 5; chọn local[4] bằng cấu hình master khi chạy local. Khi import lỗi, kiểm tra interpreter; khi gateway lỗi, kiểm tra Java và JAVA_HOME.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Trang 11. RDD – tập dữ liệu phân tán (53 giây)

RDD bất biến được chia thành partition để xử lý song song; ví dụ có hai partition nhưng không khẳng định hai máy. Lineage ghi chuỗi phụ thuộc để tính lại phần mất, cache/persist giữ dữ liệu để tái dùng, còn checkpoint ghi dữ liệu bền và cắt chuỗi dài. Ví dụ lọc số chẵn từ 1 đến 5 rồi cộng được 6; cache chỉ được vật chất hóa khi có action.

[Sources]
https://spark.apache.org/docs/3.5.8/rdd-programming-guide.html

## Trang 12. Thực thi – từ kế hoạch đến tác vụ (53 giây)

Transformation lập kế hoạch lười, action kích hoạt tính toán và có thể tạo một hoặc nhiều job. Ví dụ minh họa hai stage, cách nhau bởi shuffle khi gom nhóm; các phép hẹp như map/filter nằm trong stage. Mỗi stage có các task xử lý partition, nên cả stage trước và sau shuffle đều có task; số partition không đồng nghĩa số máy.

[Sources]
https://spark.apache.org/docs/3.5.8/job-scheduling.html

## Trang 13. 2B. Spark – dữ liệu và thư viện (10 giây)

Nối từ 2A: đã biết tài nguyên và cơ chế thực thi, nay dùng cấu trúc bảng để biểu đạt phép xử lý. Phần 2B đi từ DataFrame và tối ưu tới nguồn dữ liệu, thư viện và bản đồ pipeline.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 14. DataFrame/SQL – bảng và truy vấn (37 giây)

DataFrame và Spark SQL dùng chung bộ máy thực thi; PySpark không cung cấp typed Dataset như Scala/Java. Bảng giả định có ba giao dịch, Amount bằng Quantity nhân Price: France là 40 cộng 40 bằng 80, Germany là 30; đây không phải số liệu Northwind. Có thể tạo view sales bằng sales.createOrReplaceTempView("sales"), hoặc dùng sales.groupBy("Country").sum("Amount") để tính cùng kết quả.

[Sources]
https://spark.apache.org/docs/3.5.8/sql-programming-guide.html

## Trang 15. Schema và Catalyst – tối ưu truy vấn (37 giây)

Schema mô tả tên cột, kiểu và khả năng null, không phải bộ phận tự phân giải cột. Catalyst phân giải và tối ưu kế hoạch, sau đó có kế hoạch vật lý để thực thi. AQE dùng thống kê khi chạy để điều chỉnh kế hoạch vật lý, thể hiện bằng mũi tên phản hồi nét đứt; dùng explain("formatted") để quan sát nhưng không suy ra mức tăng tốc chỉ từ việc có AQE.

[Sources]
https://spark.apache.org/docs/3.5.8/sql-performance-tuning.html

## Trang 16. Nguồn dữ liệu – đọc thành DataFrame (37 giây)

CSV cần cấu hình header và kiểu; JSON có thể lồng cấu trúc; Parquet lưu theo cột và giữ schema. JDBC kết nối cơ sở dữ liệu qua driver, còn Hive cung cấp catalog/metastore và thông tin bảng; định dạng tệp và hệ thống lưu trữ là hai thuộc tính riêng. Trong bài toán này đọc bốn CSV theo schema trước khi xử lý.

[Sources]
https://spark.apache.org/docs/3.5.8/sql-data-sources.html

## Trang 17. Streaming – xử lý luồng (37 giây)

DStream là API Streaming thế hệ cũ, đã ngừng cập nhật; Structured Streaming là hướng được tài liệu Spark khuyến nghị. Hai sự kiện 10:00:10 và 10:00:40 thuộc cùng cửa sổ một phút, còn 10:01:05 sang cửa sổ sau. Watermark dựa trên event time và ngưỡng trễ để quản lý trạng thái; checkpoint cùng đặc tính nguồn/đích quyết định phục hồi và bảo đảm đầu cuối.

[Sources]
https://spark.apache.org/docs/3.5.8/streaming-programming-guide.html

## Trang 18. MLlib – quy trình học máy (37 giây)

Dữ liệu phải được chia train/validation/test, học biến đổi trên train và đánh giá ngoài tập huấn luyện; spark.ml dùng pipeline trên DataFrame. Ví dụ Naïve Bayes lấy R = 0,40 × 0,80 × 0,70 = 0,224 và T = 0,60 × 0,10 × 0,20 = 0,012, rồi chọn lớp có điểm lớn hơn với giả định độc lập có điều kiện. Đây là ví dụ giả định, không phải độ chính xác hay mô hình đã chạy trong demo bán hàng; dự đoán khách là hướng mở rộng.

[Sources]
https://spark.apache.org/docs/3.5.8/ml-pipeline.html

## Trang 19. GraphX – phân tích quan hệ dạng đồ thị (37 giây)

GraphX có API Scala trên RDD, biểu diễn đối tượng thành đỉnh và quan hệ thành cạnh có thuộc tính. Với đồ thị minh họa, đường A–B–C có tổng trọng số 1 + 2 = 3, tốt hơn cạnh trực tiếp A–C có trọng số 5; Pregel truyền thông điệp qua các vòng. Quan hệ khách–sản phẩm là một hướng phân tích mở rộng, chưa được chạy trong demo PySpark.

[Sources]
https://spark.apache.org/docs/3.5.8/graphx-programming-guide.html

## Trang 20. Bản đồ pipeline (37 giây)

CSV và schema tạo đầu vào để biểu đạt truy vấn DataFrame/SQL; Catalyst xây dựng và tối ưu kế hoạch. Driver lập lịch các task theo partition để join, tổng hợp và dùng cache, còn AQE điều chỉnh khi chạy. Kết quả nhỏ gồm KPI, tháng, Top được hiển thị bằng Streamlit hoặc lưu CSV/JSON/Parquet; giao dịch luồng, MLlib và GraphX là các hướng mở rộng, sau đây minh họa phần đã có kết quả trên Northwind.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 21. 3. Ứng dụng thực tế (10 giây)

Phần ứng dụng lần theo pipeline từ bốn CSV đến báo cáo tương tác. Trình bày điều kiện lọc, cách tính và bằng chứng đã có, rồi nêu phạm vi kiểm chứng.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 22. Northwind – dữ liệu đầu vào (40 giây)

Chốt France theo quốc gia khách hàng, ngày đơn từ 01/01 đến 31/12/1997 gồm cả hai đầu và Top 5 chỉ giới hạn bảng sản phẩm; Northwind mẫu thuộc giai đoạn 1996–1998. Bốn CSV có 91/830/2.155/77 dòng và nối theo khóa đã ghi; mỗi dòng sales là một cặp OrderID–ProductID. Đọc theo schema, chuyển kiểu ngày/giá/lượng/chiết khấu, kiểm tra khóa trùng/thiếu/xung đột và cách ly lỗi trước join; chiết khấu phải trong [0,1].

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; `*.orig.tex`; dữ liệu và ảnh gốc trong repo.

## Trang 23. Ghép bảng – dùng giá bán lịch sử (40 giây)

Đơn 10450 của VICTE, Victuailles en stock tại France ngày 19/02/1997 có Ikura và Tourtière; dùng giá bán lịch sử trong OrderDetails. Hai dòng tạo 24,8 × 20 × 0,8 = 396,8 và 5,9 × 6 × 0,8 = 28,32, tổng 425,12; một đơn có hai chi tiết nên phải đếm phân biệt OrderID. Join N:1 với Orders, Customers, Products giữ đủ 2.155 dòng sales theo bằng chứng gốc, có BroadcastHashJoin; cache sales để truy vấn sau có thể tái dùng.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; `*.orig.tex`; dữ liệu và ảnh gốc trong repo.
https://spark.apache.org/docs/3.5.8/

## Trang 24. Tổng hợp – quan sát kế hoạch Spark (40 giây)

KPI dùng sum doanh thu/lượng và countDistinct đơn/khách, tháng dùng năm–tháng, Top dùng nhóm sản phẩm rồi xếp doanh thu giảm dần và lấy N; thay Top N không đổi KPI. Ảnh Spark UI và formatted_plan.txt cho thấy HashAggregate/Exchange tổng hợp theo khóa, InMemoryTableScan đọc cache, AQEShuffleRead áp dụng AQE; local[4] chạy Windows trên một máy. Đây là bằng chứng lần chạy đã lưu, chưa phải phép đo tăng tốc hay lần chạy Spark mới trong phiên chỉnh slide.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; `*.orig.tex`; dữ liệu và ảnh gốc trong repo.
https://spark.apache.org/docs/3.5.8/

## Trang 25. Demo – từ bộ lọc đến báo cáo (60 giây)

Trên giao diện, chọn France, 01/01–31/12/1997, Top 5 và Spark SQL rồi chạy phân tích; nếu không có ứng dụng chạy, giải thích theo ảnh gốc. Đổi bộ lọc kích hoạt action mới và có thể đọc lại sales đã cache; chỉ thu bảng kết quả nhỏ về giao diện.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.
Tệp gốc `sections/application_frames.orig.tex`; `data/monthly.csv`, `data/top_products.csv`, `data/formatted_plan.txt`; ảnh JPG trong `figures/`. Các nguồn/ảnh này có sẵn, không tạo dữ liệu thay thế.

## Trang 26. Kết quả – doanh thu và phân bố (40 giây)

Đọc bảng KPI theo phạm vi toàn bộ và France 1997: 91 khách trong nguồn khác 89 khách có giao dịch; 45.263,3825 được hiển thị 45.263,38. Tổng 12 tháng tính lại bằng Decimal khớp KPI, tháng 12 cao nhất 7.365,36; Carnarvon Tigers đứng đầu Top 5 với 7.456,25 và lượng 128. Doanh thu sau chiết khấu, đơn vị tiền nguồn chưa xác định và chưa trừ giá vốn; các phân bố không tự chứng minh quan hệ nhân quả.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; `*.orig.tex`; dữ liệu và ảnh gốc trong repo.

## Trang 27. Kiểm chứng kết quả (40 giây)

Bảng 2.9 báo cáo gốc có các ca khách X xung đột phải cách ly cả 2 dòng, chi tiết thiếu đơn gốc, ngày 30/02/2023 và chiết khấu 1,5; đó là dữ liệu thử riêng, không phải Northwind. Mẫu tiny gồm 3 chi tiết/2 đơn/doanh thu 53 được đối chiếu trong báo cáo nhưng repo thiếu fixture nên phiên chỉnh slide chưa tính lại được 53. Bằng chứng gốc đối chiếu DataFrame/SQL, Decimal và tệp CSV/JSON/Parquet đọc lại; phạm vi mới chỉ local, chưa kiểm thử cluster hoặc mất node.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; `*.orig.tex`; dữ liệu và ảnh gốc trong repo.

## Trang 28. 4. Hadoop và tổng kết (10 giây)

Phần cuối đặt Spark trong hệ sinh thái Hadoop, rồi đánh giá lợi ích và giới hạn. Cần chọn công cụ theo dạng tác vụ và hạ tầng, không suy luận công cụ nào luôn nhanh hơn.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 29. Hadoop – hạ tầng bổ trợ cho Spark (50 giây)

HDFS lưu trữ phân tán, YARN quản lý tài nguyên, MapReduce là bộ máy xử lý lô và Common cung cấp tiện ích chung. Spark có thể dùng HDFS và chạy trên YARN, vì vậy hai hệ sinh thái có thể bổ trợ.

[Sources]
https://hadoop.apache.org/docs/r3.4.0/

## Trang 30. Spark và MapReduce (50 giây)

Spark tổ chức phép tính thành DAG và có thể cache trung gian; MapReduce thực thi map–shuffle–reduce và thường ghi đầu ra giữa các job. Spark có API bảng, Structured Streaming và MLlib, còn MapReduce cần thành phần khác cho các chức năng đó. Cả hai đều có chi phí CPU, đĩa, mạng và bộ nhớ; so tốc độ phải cùng dữ liệu, cấu hình, trạng thái cache và điều kiện đo.

[Sources]
https://hadoop.apache.org/docs/r3.4.0/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html

## Trang 31. Chọn công cụ theo tác vụ (50 giây)

Chọn Spark cho tương tác, lặp, SQL và học máy khi tài nguyên phù hợp; MapReduce có thể hợp lý cho tác vụ lô với mã và vận hành sẵn có. HDFS + YARN + Spark phối hợp lưu trữ, cấp tài nguyên và tính toán; trong bán hàng, lần đầu đọc/chuẩn hóa/ghép rồi vật chất hóa cache, những lần đổi bộ lọc sau có thể tái dùng sales. Cache vẫn tốn RAM, có thể spill hoặc bị tính lại khi mất, và phải unpersist khi hết nhu cầu; so sánh tốc độ cần cùng dữ liệu, cấu hình và trạng thái cache.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; `*.orig.tex`; dữ liệu và ảnh gốc trong repo.
https://spark.apache.org/docs/3.5.8/

## Trang 32. Ưu điểm và rủi ro (50 giây)

Ưu điểm API, tối ưu và tái sử dụng luôn đi kèm giới hạn tài nguyên; collect quá nhiều làm driver tràn RAM, còn skew/shuffle có thể gây nghẽn. Phải quản lý cache/unpersist và thử phục hồi; lineage không thay cho toàn bộ cơ chế phục hồi ứng dụng. Bằng chứng của demo chỉ ở mẫu local, chưa kiểm thử cluster, vượt RAM, streaming hoặc mất node.

[Sources]
https://spark.apache.org/docs/3.5.8/rdd-programming-guide.html

## Trang 33. Kết luận – từ kiến thức đến kiểm chứng (50 giây)

Chốt ba ý: xác định đúng bài toán dữ liệu, hiểu Spark như nền tảng xử lý thống nhất và đối chiếu kết quả ứng dụng. Bước tiếp theo là đo có kiểm soát, thử cluster và phục hồi, sau đó mới mở rộng xử lý luồng.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 34. Tài liệu tham khảo (15 giây)

Giới thiệu nguồn chính thức theo đúng phiên bản Spark 3.5.8 và Hadoop 3.4.0, cùng NIST, Microsoft và báo cáo gốc. Các khẳng định về kết quả Northwind thuộc bằng chứng của báo cáo và tệp dữ liệu trong repo, không phải benchmark công khai.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

## Trang 35. Cảm ơn (10 giây)

Cảm ơn giảng viên và người nghe. Mời trao đổi về cách tính chỉ số, lựa chọn công cụ hoặc giới hạn thực nghiệm.

[Sources]
Báo cáo gốc `CSDL_BaoCao (1).pdf`; nguồn `*.orig.tex`.

