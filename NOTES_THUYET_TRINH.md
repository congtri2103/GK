# Ghi chú thuyết trình – bản 31 slide

Lời dẫn là gợi ý tự nhiên, không đọc nguyên văn. Mỗi slide có 2–3 câu; đoạn [Sources] không đọc thành lời. Thời lượng là kế hoạch, chưa tập dượt.

| Người | Phụ trách | Thời gian nói |
|---|---|---|
| Phạm Nhật Quang | Slide 3–6; giới thiệu 1–2 | 1 phút 50 giây + 25 giây mở đầu |
| Trần Xuân Vũ | 2.1. Nền tảng và thực thi, slide 7–11 | 2 phút 15 giây |
| Nguyễn Ngọc Tuấn | 2.2. Xử lý dữ liệu và thư viện, slide 12–18 | 3 phút 05 giây |
| Nguyễn Công Trí | Slide 19–25 | 3 phút + tối đa 45 giây demo |
| Nguyễn Minh Thao | Slide 26–31 | 2 phút 30 giây |

Tổng phần nói **13 phút 05 giây**; tính cả demo là **13 phút 50 giây**. Nhãn phân công chỉ có trong file này; trên slide chỉ có tên thành viên ở bìa.

## Slide 1. Bìa (10 giây)

Giới thiệu chủ đề, nhóm và mục tiêu của bài trong một câu. Người nghe sẽ theo dõi cách dữ liệu bán hàng được biến thành báo cáo, rồi đánh giá lựa chọn công cụ.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 2. Nội dung chính (15 giây)

Nêu mạch từ yêu cầu dữ liệu đến Spark, Northwind và đánh giá Hadoop. Nêu rõ năm phần: Big Data, Apache Spark, ứng dụng, Demo, so sánh với Hadoop và tổng kết.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 3. Big Data vượt khả năng xử lý hiện có (25 giây)

Big Data được đánh giá tương đối với giải pháp hiện có: một tập dữ liệu có thể khó vì dung lượng, tốc độ hoặc độ phức tạp. Lần lượt giải thích năm đặc trưng 5V và nhấn mạnh dữ liệu phải đáng tin mới phục vụ được mục tiêu. Mốc đánh giá thực tế là thời gian, chi phí và tài nguyên, không phải một ngưỡng dung lượng chung.

[Sources]
https://doi.org/10.6028/NIST.SP.1500-1r2

## Slide 4. Nhu cầu thực tế dẫn đến khó khăn kỹ thuật (30 giây)

Từ bốn câu hỏi trong bán lẻ, ngân hàng, y tế và tiếp thị, chỉ ra vì sao cùng dữ liệu nhưng yêu cầu xử lý khác nhau. Khi vượt RAM, khác lược đồ, sai khóa hay trễ sự kiện, kết quả có thể chậm hoặc sai. Vì thế phải chốt câu hỏi nghiệp vụ trước khi chọn công cụ.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 5. Theo lô và theo luồng đáp ứng nhịp khác nhau (25 giây)

Báo cáo doanh thu tháng dùng tập dữ liệu hữu hạn đã chốt, còn cảnh báo giao dịch cần xử lý khi sự kiện đang đến. Với luồng, trạng thái và sự kiện đến muộn phải được quản lý thêm ngoài chất lượng dữ liệu. Northwind trong bài là bước minh họa theo lô, chưa phải hệ thống luồng thật.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 6. Công cụ Big Data để lại nhu cầu phối hợp (30 giây)

Phân biệt nơi lưu dữ liệu, hạ tầng cấp tài nguyên, bộ máy tính toán và công cụ phân tích. Nhu cầu bán hàng còn đòi hỏi ghép bốn nguồn, tổng hợp và đổi bộ lọc mà có thể tái dùng kết quả. Đây là lý do chuyển sang Spark và giao phần trình bày cho người tiếp theo.

**Bàn giao:** Phạm Nhật Quang bàn giao cho Trần Xuân Vũ trước slide 7.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 7. Spark dùng chung lõi cho nhiều kiểu xử lý (25 giây)

Spark Core là nền thực thi chung cho SQL/DataFrame và các thư viện mở rộng. Nhắc ngắn các API Python, Scala, Java, R, SQL và nguồn gốc AMPLab, Berkeley năm 2009. DAG biểu diễn công việc bằng đồ thị có hướng không chu trình; ví dụ sắp dùng là cộng số tiền bán hàng theo quốc gia.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Slide 8. Driver điều phối, executor tính toán (30 giây)

Driver nhận chương trình và điều phối task, cluster manager cấp tài nguyên, còn executor tính toán và có thể giữ cache. Standalone, YARN và Kubernetes là các lựa chọn quản lý cụm; lưu trữ dùng chung trao đổi dữ liệu với executor. local[4] của demo chỉ dùng bốn luồng trên một máy Windows, không chứng minh khả năng chạy cụm.

[Sources]
https://spark.apache.org/docs/3.5.8/cluster-overview.html

## Slide 9. PySpark bắt đầu từ một phiên làm việc (20 giây)

Tạo môi trường ảo cho Python 3.11, cài pyspark==3.5.8 và chuẩn bị JDK 17/JAVA_HOME trước khi chạy bốn dòng mã. getOrCreate tạo hoặc dùng lại SparkSession, phép đếm range(5) phải bằng 5 để biết môi trường cơ bản đã hoạt động. Nếu import lỗi thì xem interpreter và gói đã cài; nếu gateway lỗi thì xem Java và JAVA_HOME.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Slide 10. RDD chia dữ liệu để xử lý song song (30 giây)

Trong ví dụ học tập, mỗi dòng đã được chuyển thành cặp Country và Amount từ lượng nhân giá. Hai partition phân phối ba cặp dữ liệu và reduceByKey cộng theo Country, nên France là 40 cộng 40 bằng 80, Germany là 30. RDD bất biến, lineage hỗ trợ tính lại, cache/persist giữ kết quả còn checkpoint lưu bền để cắt chuỗi dài.

[Sources]
https://spark.apache.org/docs/3.5.8/rdd-programming-guide.html

## Slide 11. Spark chỉ tính toán khi có yêu cầu (30 giây)

Transformation mới khai báo phép tính, còn action như count hoặc collect kích hoạt thực thi và có thể sinh nhiều job. Sơ đồ minh họa một job có hai stage, trong đó map chuẩn bị cặp Country/Amount trước khi shuffle đưa cùng quốc gia về để cộng. Mỗi stage đều có task xử lý partition, không được đồng nhất partition với máy; sau đây chuyển từ lõi sang cách mô tả bảng.

**Bàn giao:** Trần Xuân Vũ bàn giao cho Nguyễn Ngọc Tuấn trước slide 12.

[Sources]
https://spark.apache.org/docs/3.5.8/rdd-programming-guide.html

## Slide 12. DataFrame/SQL diễn đạt truy vấn dạng bảng (35 giây)

Ở phần trước, Spark đã chia việc và thực thi song song; DataFrame cho phép mô tả dữ liệu bằng tên cột và kiểu thay vì xử lý từng bản ghi. DataFrame API và SQL là hai cách diễn đạt cùng phép lọc, nối, tổng hợp, nên ví dụ vẫn trả France 80 và Germany 30. Muốn truy vấn đúng, bước đầu tiên là đọc dữ liệu đúng kiểu.

[Sources]
https://spark.apache.org/docs/3.5.8/sql-programming-guide.html

## Slide 13. Nhiều nguồn dữ liệu cùng thành DataFrame (25 giây)

Dữ liệu có thể đến từ tệp CSV/JSON/Parquet, cơ sở dữ liệu qua JDBC hoặc bảng Hive, rồi được xử lý dưới dạng DataFrame. Schema cho biết kiểu cột nhưng không tự xác nhận khóa, miền giá trị hay tính đúng nghiệp vụ. Báo cáo Northwind vì vậy đọc CSV rồi kiểm tra dữ liệu trước khi tổng hợp và lưu Parquet.

[Sources]
https://spark.apache.org/docs/3.5.8/sql-data-sources.html

## Slide 14. Catalyst và AQE tối ưu truy vấn (30 giây)

Khi đã mô tả phép phân tích bằng DataFrame hoặc SQL, Spark lập kế hoạch thực hiện. Catalyst có thể đẩy bộ lọc, bỏ cột không cần và chọn cách nối; AQE điều chỉnh thêm dựa trên thống kê trong lúc chạy. explain và Spark UI giúp quan sát kế hoạch, còn muốn so tốc độ vẫn phải có phép đo riêng.

[Sources]
https://spark.apache.org/docs/3.5.8/sql-performance-tuning.html

## Slide 15. Streaming xử lý dữ liệu đang đến (25 giây)

Cách biểu đạt bằng DataFrame được mở rộng sang nguồn liên tục trong Structured Streaming: đơn mới bổ sung vào bảng và kết quả được cập nhật. Watermark quản lý dữ liệu trễ theo thời gian sự kiện, checkpoint hỗ trợ phục hồi nhưng bảo đảm còn phụ thuộc nguồn và nơi ghi. DStream là API cũ; ứng dụng Northwind hiện chỉ xử lý dữ liệu theo lô.

[Sources]
https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html

## Slide 16. MLlib học từ dữ liệu bán hàng (25 giây)

Sau khi mô tả được doanh thu đã phát sinh, nhu cầu có thể mở rộng sang dự đoán, phân nhóm khách hoặc gợi ý sản phẩm. MLlib cung cấp công cụ tạo đặc trưng, huấn luyện và đánh giá qua API DataFrame spark.ml; phải tách tập học và đánh giá trước khi triển khai. Bảng chỉ minh họa các khả năng, báo cáo bán hàng chưa huấn luyện mô hình nào.

[Sources]
https://spark.apache.org/docs/3.5.8/ml-guide.html

## Slide 17. GraphX mô hình hóa quan hệ (25 giây)

Nếu câu hỏi nằm ở mối liên kết giữa các đối tượng, GraphX biểu diễn dữ liệu bằng đỉnh, cạnh và thuộc tính. Đồ thị ba đỉnh chỉ giúp nhận biết cấu trúc quan hệ; không cần trình bày từng vòng thuật toán, còn PageRank và thành phần liên thông là các nhóm ứng dụng. GraphX dùng API Scala và không thuộc demo PySpark.

[Sources]
https://spark.apache.org/docs/3.5.8/graphx-programming-guide.html

## Slide 18. Báo cáo chỉ dùng một phần của Spark (20 giây)

Báo cáo Northwind dùng phần xử lý bảng: đọc CSV, kiểm tra schema/khóa, nối, lọc và tổng hợp bằng DataFrame/SQL. Cache tái dùng dữ liệu khi đổi bộ lọc, Catalyst/AQE hỗ trợ kế hoạch truy vấn; Streaming, MLlib và GraphX mới là hướng mở rộng. Phần sau điểm qua các ứng dụng trong mục 2.6 rồi đi vào minh họa Northwind.

**Bàn giao:** Nguyễn Ngọc Tuấn bàn giao cho Nguyễn Công Trí trước slide 19.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Slide 19. Spark được ứng dụng theo bốn hướng chính (20 giây)

Theo đúng mục 2.6.1–2.6.4, Spark được dùng để tích hợp/tổng hợp dữ liệu, học máy, xử lý luồng và phân tích quan hệ hoặc gợi ý sản phẩm. Chỉ nêu mỗi nhóm một ví dụ có trong báo cáo: doanh thu tháng, K-means cho khách hàng, đếm lỗi dịch vụ và quan hệ tài khoản/trang web. Từ bốn nhóm này, phần sau chọn minh họa bán hàng để kiểm tra schema, join, tổng hợp và thực thi.

[Sources]
`CSDL_BaoCao (1).pdf`, mục 2.6.1–2.6.4; trang in 34, trang PDF 35.

## Slide 20. Northwind dùng để kiểm tra tính đúng (25 giây)

Mục tiêu của minh họa là kiểm tra việc tích hợp và tổng hợp bốn bảng, không chứng minh dữ liệu mẫu Northwind là Big Data. Bốn bảng lần lượt có 91 khách hàng, 830 đơn, 2.155 chi tiết và 77 sản phẩm, với khoảng ngày 04/07/1996–06/05/1998. Theo quan hệ một–nhiều, kiểm tra khóa ở phía một trước khi nối giúp tránh nhân bản giao dịch; sau nối mỗi dòng vẫn ứng với một cặp đơn và sản phẩm.

[Sources]
`CSDL_BaoCao (1).pdf`, mục 2.6.5.1; trang in 35, trang PDF 36.

## Slide 21. Dữ liệu được kiểm tra trước khi tổng hợp (25 giây)

Quy trình trong báo cáo bắt đầu bằng đọc CSV theo schema chuỗi, chuyển kiểu và kiểm tra khóa, rồi nối N:1 và tính doanh thu trước khi lọc/tổng hợp. Dòng sai được cách ly kèm nguyên nhân; bản trùng hoàn toàn được loại, còn xung đột và khóa ngoại thiếu phải được xử lý trước khi nối để giữ 2.155 chi tiết Northwind. Công thức dùng giá tại dòng chi tiết nhân lượng và một trừ chiết khấu, chưa trừ giá vốn hoặc thuế/phí nên không gọi là lợi nhuận.

[Sources]
`CSDL_BaoCao (1).pdf`, mục 2.6.5.1–2.6.5.2; trang in 35–36, trang PDF 36–37.

## Slide 22. Lọc và tổng hợp theo cùng phạm vi (25 giây)

Lọc theo Country của khách hàng và OrderDate của đơn, lấy cả hai đầu khoảng ngày; ví dụ giao diện chọn France năm 1997 và Top 5. KPI dùng tổng doanh thu Decimal, tổng Quantity và đếm phân biệt OrderID/CustomerID; tháng phải kèm năm, còn Top sản phẩm xếp thêm ProductID để xử lý hòa doanh thu và không làm thay đổi KPI. DataFrame/SQL được đối chiếu cùng bộ lọc, sau đó đối chiếu thêm Decimal độc lập, chỉ thu các bảng kết quả nhỏ lên giao diện và xuất tệp.

[Sources]
`CSDL_BaoCao (1).pdf`, mục 2.6.5.3; trang in 37, trang PDF 38.

## Slide 23. Đọc kết quả theo đúng bộ lọc (30 giây)

Theo Bảng 2.10, France năm 1997 cho doanh thu 45.263,3825, 39 đơn, 9 khách và lượng 1.807; toàn bộ dữ liệu cho 1.265.793,0395, 830 đơn, 89 khách và 51.317. Có 91 khách nguồn nhưng 89 khách phát sinh giao dịch; Carnarvon Tigers đứng đầu Top 5 với 7.456,25 và lượng 128, còn tổng bảng tháng bằng KPI và tháng 12 cao nhất 7.365,36 theo CSV đi kèm. Tiền theo đơn vị nguồn chưa xác định, giao diện làm tròn hai chữ số nhưng slide giữ số Decimal đầy đủ.

[Sources]
`CSDL_BaoCao (1).pdf`, mục 2.6.5.4; trang in 38, trang PDF 39; data/monthly.csv và data/top_products.csv.

## Slide 24. Quan sát kế hoạch Spark trong chế độ local (30 giây)

Bảng 2.11 ghi nhận đọc cache, nối broadcast, gom nhóm/shuffle và đọc shuffle sau điều chỉnh AQE trong kế hoạch thực tế. Báo cáo chỉ xác nhận ứng dụng DataFrame/SQL chạy local[4] trên Windows; bốn luồng không ấn định số task của mọi stage, và tổng job cả phiên không phải số job của một truy vấn. Chưa có kiểm chứng cluster, streaming hay mức tăng tốc; RDD là ví dụ học tập riêng, không phải phần nghiệp vụ bán hàng.

[Sources]
`CSDL_BaoCao (1).pdf`, mục 2.6.5.5; trang in 39, trang PDF 40.

## Slide 25. Đối chiếu kết quả trước khi xem demo (25 giây)

Giải thích vì sao có thể tin báo cáo: số dòng giữ đúng khi ghép, DataFrame/SQL khớp nhau, tính độc lập và đọc lại tệp cho cùng kết quả theo bằng chứng gốc. Chuyển sang demo bằng cách chọn France/1997/Top 5, bấm Phân tích, xem KPI và biểu đồ, mở tab Spark hoạt động rồi tải báo cáo. Repo hiện chỉ có bằng chứng và đầu ra, nên không khẳng định đã chạy lại ứng dụng trong phiên chỉnh slide; nếu môi trường demo chưa sẵn thì trình bày miệng các bước và không bật ảnh cũ.

**Bàn giao:** Nguyễn Công Trí dành tối đa 45 giây demo, rồi bàn giao cho Nguyễn Minh Thao trước slide 26.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.
Báo cáo gốc, `data/monthly.csv`, `data/top_products.csv`, `data/formatted_plan.txt`; không dùng ảnh cũ như bằng chứng của lần demo mới.

## Slide 26. Spark và Hadoop có thể bổ trợ nhau (25 giây)

Hadoop và Spark thường xuất hiện cùng nhau nhưng tên Hadoop bao trùm cả hạ tầng lẫn MapReduce. Trong sơ đồ, MapReduce nằm trong hệ Hadoop, còn Spark nằm ngoài và dùng được HDFS/YARN. Vì vậy phần so sánh tiếp theo đặt hai bộ máy tính toán cạnh nhau, không coi Spark thay toàn bộ Hadoop.

[Sources]
https://hadoop.apache.org/docs/r3.4.0/

## Slide 27. Một bài toán có hai cách thực thi (30 giây)

Cùng thao tác lọc, nối và tổng hợp được tổ chức thành các job MapReduce với dữ liệu trung gian ghi đĩa. Spark mô tả DAG và có thể giữ sales trong cache để truy vấn đổi bộ lọc tái dùng phần đọc/ghép. Spark vẫn có I/O, shuffle và spill khi thiếu bộ nhớ, nên sơ đồ không có ý nghĩa khẳng định nhanh hơn một số lần cố định.

[Sources]
https://hadoop.apache.org/docs/r3.4.0/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html

## Slide 28. Chọn engine theo tác vụ và tài nguyên (30 giây)

Đọc bảng từ mô hình và trung gian đến tác vụ lặp, API/thư viện, tài nguyên và tình huống phù hợp. Spark thuận cho tương tác, lặp, máy học hoặc luồng khi tài nguyên phù hợp; MapReduce có thể hợp lý với lô một lượt và mã/vận hành sẵn có. Khi cần lưu trữ và cấp tài nguyên Hadoop, có thể phối hợp HDFS + YARN + Spark; mọi so tốc độ phải cùng điều kiện đo.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Slide 29. Thực nghiệm local chưa đủ để suy rộng (25 giây)

Bằng chứng hiện có giới hạn ở Northwind chạy local; chưa thử vượt RAM, cluster, tăng tốc, luồng thật hay mất node. collect quá lớn có thể làm driver tràn RAM, lệch khóa làm shuffle/task chậm, cache phải có unpersist và cơ chế trạng thái/phục hồi cần kiểm tra. Những giới hạn này quyết định phép thử tiếp theo, không phủ nhận vai trò của minh họa đã có.

[Sources]
https://spark.apache.org/docs/3.5.8/tuning.html

## Slide 30. Báo cáo cần dữ liệu và xử lý đúng (25 giây)

Kết lại bằng ba ý liên tiếp: mục tiêu và dữ liệu đáng tin, một engine Spark cho xử lý/truy vấn/thư viện, và Northwind nối bốn tệp với báo cáo có đối chiếu. Hướng tiếp theo là đo có kiểm soát trên dữ liệu lớn, thử cluster và phục hồi. Khi có bằng chứng vận hành, có thể mở rộng sang luồng và học máy.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 31. Cảm ơn thầy/cô và các bạn (15 giây)

Cảm ơn thầy/cô và các bạn, đồng thời chỉ rõ các tài liệu để tra cứu thêm. Mời trao đổi về định nghĩa chỉ số, cách ghép, lựa chọn công cụ hoặc phạm vi thực nghiệm.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Chuẩn bị lệnh cho ví dụ Spark chung

Đây là mã tham khảo để chạy khi có môi trường Spark, không phải kết quả chạy mới trong phiên thiết kế slide.

```python
from pyspark.sql import SparkSession, functions as F
spark = SparkSession.builder.master("local[4]").getOrCreate()
rows = [("France", 2, 20), ("France", 4, 10), ("Germany", 3, 10)]
sales = spark.createDataFrame(rows, ["Country", "Quantity", "Price"])
sales = sales.withColumn("Amount", F.col("Quantity") * F.col("Price"))
api = sales.groupBy("Country").sum("Amount")
sales.createOrReplaceTempView("s")
q = spark.sql("SELECT Country, SUM(Amount) FROM s GROUP BY Country")
q.explain("formatted")
parts = [[("France", 40), ("Germany", 30)], [("France", 40)]]
pairs = spark.sparkContext.parallelize(parts, 2).flatMap(lambda p: p)
totals = pairs.reduceByKey(lambda a, b: a + b)
```

Kỳ vọng minh họa: France 80, Germany 30. Với CSV có header, cần thêm `option("header", True)`; lệnh rút gọn trên slide chỉ minh họa khai báo schema. Không tự thêm ảnh vào PDF hiện tại: chạy lại demo, chụp ảnh đúng bộ lọc rồi mới mở các frame `TODO-DEMO` và kiểm tra tổng trang.

Số 53 và hai điểm thư rác đã bỏ khỏi nội dung trình chiếu. Không dùng chúng trong lời nói trừ khi có dữ liệu và mục đích minh họa được xác nhận lại.

## Điều chỉnh câu chữ sau góp ý

Giữ thứ tự 31 slide, bố cục và sơ đồ đã có; chủ yếu sửa cách diễn đạt. Bỏ nhãn “Cần nhớ”, không dùng “Trong pipeline”, “Ví dụ:” hoặc câu chuyển kiểu mũi tên. Slide 12–18 đi từ xử lý bảng đến nguồn/schema, tối ưu truy vấn, thư viện mở rộng và phạm vi ứng dụng; mã đọc tệp và các vòng cập nhật thuật toán không trình bày trên slide.

Phần ứng dụng đã đối chiếu với `CSDL_BaoCao (1).pdf`, mục 2.6.5, trang PDF 36–40 (trang in 35–39): bốn bảng, công thức doanh thu, kiểm tra chất lượng, đối chiếu kết quả, quan sát thực thi local. Báo cáo mới có ghi kết quả fixture 53 nhưng không có đầu vào fixture trong repo, nên không khôi phục số này lên slide và không coi là phép tính đã chạy lại.

## Phần chữ cuối slide

Theo yêu cầu mới, các câu chốt/ghi chú riêng ở đáy slide đã được bỏ khỏi PDF. Phần giải thích tương ứng vẫn có thể dùng khi nói, đặc biệt định nghĩa DAG, local[4], phạm vi thư viện và lưu ý đơn vị tiền; không cần thêm lại thành dòng cuối slide.

## Hai phần Apache Spark

Mục lục và header đã ghi rõ **2.1. Nền tảng và thực thi** (slide 7–11: tổng quan, kiến trúc, PySpark, RDD, thực thi) và **2.2. Xử lý dữ liệu và thư viện** (slide 12–18: DataFrame/SQL, nguồn/schema, Catalyst/AQE, Streaming, MLlib, GraphX, ứng dụng). Giữ điểm chuyển người trước slide 12, không thêm trang ngăn cách hoặc tên người trình bày trên slide. Tổng bài vẫn 31 trang và năm phần chính.

## Ví dụ đơn hàng đã chuyển khỏi slide chính

Ví dụ cũ của đơn **10450**, ngày **19/02/1997**, khách Victuailles en stock tại France: Ikura, 20 × 24,8 × (1 − 20%) = **396,8**; Tourtière, 6 × 5,9 × (1 − 20%) = **28,32**; tổng **425,12**. Các giá trị này được lưu để truy vết bản cũ, không được trình bày như ví dụ có trong mục 2.6 của báo cáo được chỉ định. Slide chính thay ví dụ này bằng nội dung lọc/tổng hợp và phạm vi thực thi đúng theo báo cáo.

## Nguồn cho phần ứng dụng đã sửa

Phần 3 lấy **toàn bộ mục 2.6** của `CSDL_BaoCao (1).pdf`, không chỉ 2.6.5. Slide 19 tóm tắt 2.6.1–2.6.4; slide 20–24 lần lượt theo 2.6.5.1–2.6.5.5. Các dẫn nguồn ghi rõ số trang in và trang PDF để đối chiếu.
