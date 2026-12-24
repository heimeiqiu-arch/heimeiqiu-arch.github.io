---
title: "Lỗi từ chối thẻ Code 57, Code 14 và Restricted: cách đọc mã và xử lý đúng thứ tự"
slug: "ma-loi-tu-choi-the-57-14-card-restricted"
date: 2026-12-24
draft: false
categories:
  - "Thanh toán quốc tế"
  - "Thẻ ảo & Xử lý lỗi"
tags:
  - "Decline Code 57"
  - "Decline Code 14"
  - "Card Restricted"
  - "ISO 8583"
  - "MCC"
  - "thẻ ảo"
description: "Hướng dẫn phân biệt Decline Code 57, Code 14 và trạng thái Restricted theo chuẩn ISO 8583, kiểm tra MCC, bật thanh toán quốc tế và xử lý đúng thứ tự."
---

Khi giao dịch bị từ chối với mã `57`, mã `14` hoặc trạng thái `Restricted`, bạn cần ngừng bấm thanh toán lại ngay và xác định lỗi nằm ở dữ liệu số thẻ hay ở chính sách cấp phép của thẻ. Mã `14` báo hiệu số thẻ không hợp lệ, đã đóng hoặc nhập sai ký tự; mã `57` cho biết thẻ hợp lệ nhưng không được phép thực hiện loại giao dịch đó; còn `Restricted` là trạng thái giới hạn phạm vi chi tiêu, quốc gia, kênh thanh toán hoặc mã ngành hàng (MCC) của thẻ. Điều kiện tối thiểu để kiểm tra đúng nguyên nhân là đối chiếu đồng thời 4 thông tin: mã phản hồi thô từ cổng thanh toán, trạng thái hoạt động của thẻ trong ứng dụng phát hành, quyền thanh toán trực tuyến/quốc tế và danh mục MCC của đơn vị bán hàng.

## Cách đọc mã 57, 14 và trạng thái Restricted theo chuẩn ISO 8583

Trong thông điệp thanh toán thẻ theo chuẩn ISO 8583, mã phản hồi nằm ở trường dữ liệu DE 39 (Response Code) và thường gồm 2 ký tự số do đơn vị phát hành thẻ (issuer) trả về qua mạng lưới thẻ tới đơn vị thanh toán (acquirer) và cổng thanh toán (payment gateway). Khi hiển thị cho người dùng, một số cổng thanh toán giữ nguyên mã số `57` hoặc `14`, trong khi các cổng khác chuyển mã đó thành nhãn văn bản dễ hiểu hơn như `Transaction not permitted`, `Invalid card number` hoặc `Restricted`.

Trường hợp trạng thái `Restricted` không luôn tương ứng với một mã số duy nhất. Ở tầng quản trị thẻ ảo hoặc hệ thống kiểm soát rủi ro của gateway, nhãn này có thể được gán cho mã `62` (Restricted card), mã `57` (giao dịch không được phép) hoặc quy tắc chặn nội bộ trước khi giao dịch kịp đi tới ngân hàng phát hành. Ngược lại, trường DE 18 (Merchant Category Code – MCC) mang mã 4 chữ số phân loại ngành hàng của người bán; hệ thống của đơn vị phát hành sẽ đối chiếu DE 18 cùng quốc gia chấp nhận thẻ và kênh giao dịch (không xuất trình thẻ vật lý – CNP) để quyết định duyệt hay trả mã `57`.

| Mã hoặc nhãn hiển thị | Tên kỹ thuật gần nhất | Tầng thường phát sinh | Nguyên nhân phổ biến | Việc cần kiểm tra đầu tiên |
| --- | --- | --- | --- | --- |
| Decline Code `57` | Transaction not permitted to cardholder (DE 39 = 57) | Đơn vị phát hành thẻ | Tắt thanh toán online/quốc tế, chặn thanh toán định kỳ, lệch MCC được phép, thẻ chưa mở quyền cho loại giao dịch này | Mở phần cài đặt kênh giao dịch, quốc gia và giới hạn MCC của thẻ |
| Decline Code `14` | Invalid card number (DE 39 = 14) | Gateway, mạng lưới thẻ hoặc đơn vị phát hành | Nhập sai số thẻ, thừa khoảng trắng khi dán, sai thuật toán kiểm tra Luhn, thẻ ảo đã hủy hoặc bị thay thế | Đối chiếu lại từng chữ số PAN, hạn dùng, CVV và xác nhận thẻ chưa bị đóng |
| Trạng thái `Restricted` | Thường ánh xạ từ DE 39 = 62, 57 hoặc rule nội bộ | Hệ thống thẻ ảo, gateway hoặc bộ lọc rủi ro | Thẻ bị khóa tạm thời, giới hạn theo khu vực địa lý, chặn nhóm ngành nhạy cảm, chạm quy tắc chống gian lận | Xem thông báo chi tiết trên ứng dụng phát hành và lịch sử chặn gần nhất |

Một lỗi hay gặp ở thẻ ảo dùng một lần hoặc thẻ đã gia hạn là gateway vẫn trả mã `14` dù người dùng chép đúng số thẻ cũ. Lý do là dãy số thẻ đã bị vô hiệu hóa phía issuer nên hệ thống định tuyến không còn nhận diện đây là số thẻ hợp lệ cho giao dịch mới.

## Kiểm tra MCC, thanh toán quốc tế và quy tắc sử dụng thẻ

Với giao dịch mua phần mềm, tên miền, máy chủ đám mây hoặc dịch vụ nước ngoài, mã `57` và `Restricted` thường xuất phát từ lệch quy tắc sử dụng hơn là do thiếu số dư. Nếu bạn đã kiểm tra tiền đủ nhưng vẫn bị chặn ở các trường hợp khác nhau, có thể đối chiếu thêm tại bài [Vì Sao Thẻ Còn Đủ Tiền Nhưng Thanh Toán Online Vẫn Bị Từ Chối?](/posts/越南语/cbpayments-the-con-du-tien-thanh-toan-online-bi-tu-choi/) để tách bạch lỗi số dư với lỗi cấp phép.

Trước khi yêu cầu hỗ trợ, hãy rà soát lần lượt các nhóm cấu hình sau trong ứng dụng quản lý thẻ:

1. Kênh thanh toán trực tuyến và quốc tế phải đang bật đồng thời. Nhiều thẻ mặc định cho phép thanh toán nội địa hoặc POS vật lý, nhưng chặn giao dịch không xuất trình thẻ (Card-Not-Present) và giao dịch xuyên biên giới.
2. Danh mục MCC của người bán có nằm trong danh sách cho phép hoặc danh sách chặn hay không. Một số thẻ ảo doanh nghiệp hoặc thẻ phân ngân sách chỉ duyệt các MCC phần mềm, quảng cáo hoặc du lịch; chỉ cần cổng thanh toán của người bán khai báo MCC khác với dự kiến (ví dụ dịch vụ lưu trữ dùng MCC đại lý trung gian), đơn vị phát hành sẽ trả mã `57`.
3. Chế độ giao dịch định kỳ (recurring) và lưu thẻ trên hồ sơ thanh toán có bị hạn chế không. Các gói đăng ký tự gia hạn hoặc giao dịch ủy quyền `0` đơn vị tiền tệ để xác minh thẻ dễ bị chặn nếu thẻ chỉ mở thanh toán một lần.
4. Quốc gia đặt đơn vị chấp nhận thanh toán (acquirer country) có trùng với quốc gia hiển thị trên website bán hàng hay không. Nhiều nền tảng bán hàng toàn cầu xử lý thẻ qua pháp nhân trung gian tại một quốc gia khác, khiến bộ lọc vùng địa lý đánh dấu `Restricted`.
5. Giới hạn mỗi giao dịch, giới hạn theo ngày hoặc theo tháng vẫn còn dư sau khi tính chênh lệch tỷ giá quy đổi ngoại tệ.

## Thứ tự xử lý đúng để không kích hoạt khóa rủi ro

Bấm thử thanh toán liên tiếp khi chưa sửa nguyên nhân gốc dễ khiến hệ thống chống gian lận nâng mức chặn từ `57` hoặc `Restricted` sang khóa toàn bộ thẻ. Bạn nên xử lý theo đúng trình tự dưới đây để giảm số lần thử thất bại.

| Thứ tự | Hạng mục cần kiểm tra | Nơi kiểm tra | Dấu hiệu đạt yêu cầu để thử lại |
| --- | --- | --- | --- |
| Bước 1 | Ghi lại thông tin lần bị từ chối đầu tiên | Màn hình thanh toán và thông báo thẻ | Có mã lỗi gốc (`57`, `14`, `Restricted`), thời gian, số tiền, tiền tệ và tên đơn vị thu tiền |
| Bước 2 | Kiểm tra trạng thái sống và độ chính xác của thẻ | Ứng dụng phát hành thẻ và form nhập liệu | Thẻ đang hoạt động, chưa hết hạn, không bị hủy/đổi số; PAN dán không thừa khoảng trắng |
| Bước 3 | Kiểm tra quyền kênh, quốc gia và MCC | Cài đặt chi tiêu của thẻ | Đã bật thanh toán online, thanh toán quốc tế, giao dịch định kỳ (nếu cần) và không bị chặn MCC |
| Bước 4 | Rà soát điều kiện phía website bán hàng | Trang thanh toán và thông tin pháp nhân bán | Đúng loại mạng lưới thẻ được hỗ trợ, đúng địa chỉ thanh toán và đơn vị tiền tệ dự kiến |
| Bước 5 | Thực hiện đúng một lần thanh toán thử | Trang checkout sau khi đã lưu cấu hình | Chỉ thử lại sau khi chờ vài phút để cài đặt mới đồng bộ về hệ thống duyệt giao dịch |

Nếu giao dịch được thực hiện trên website nước ngoài lần đầu, bạn nên rà soát thêm các mục ở bài [Cần Kiểm Tra Gì Trước Khi Thanh Toán Online Trên Website Nước Ngoài?](/posts/越南语/cbpayments-kiem-tra-truoc-khi-thanh-toan-website-nuoc-ngoai/) trước khi thử thanh toán ở Bước 5. Điều này giúp phát hiện sớm các sai lệch về loại tiền tệ, tên miền thu tiền hoặc yêu cầu địa chỉ thanh toán (AVS) vốn hay đi kèm thông báo từ chối chung chung.

Trong trường hợp mã `14` xuất hiện khi bạn nhập thủ công, hãy gõ lại từng nhóm 4 số thay vì sao chép từ ghi chú hoặc trình quản lý mật khẩu để loại trừ ký tự ẩn. Nếu dùng thẻ ảo, đối chiếu 4 số cuối hiển thị trên trang checkout với 4 số cuối của thẻ đang hoạt động trong ứng dụng để chắc chắn trình duyệt không tự động điền (autofill) một thẻ cũ đã khóa.

## Khi nào cần gửi yêu cầu cho đơn vị phát hành thẻ

Bạn không thể tự gỡ lỗi `57`, `14` hoặc `Restricted` nếu giới hạn nằm ở chính sách cấp đầu BIN của ngân hàng, khóa rủi ro tự động ở tầng phát hành hoặc lệch MCC do acquirer khai báo cứng. Khi đã kiểm tra đủ 5 bước trên mà giao dịch vẫn trả cùng một mã lỗi, hãy liên hệ bộ phận hỗ trợ của đơn vị phát hành thay vì tiếp tục đổi website hay thử thẻ nhiều lần.

Khi gửi yêu cầu, hãy chuẩn bị bộ thông tin gọn và chính xác theo hướng dẫn tại bài [Cách Chuẩn Bị Bằng Chứng Khi Gửi Yêu Cầu Hỗ Trợ Thanh Toán Online](/posts/越南语/cbpayments-chuan-bi-bang-chung-ho-tro-thanh-toan-online/), bao gồm 4 số cuối của thẻ, mốc thời gian kèm múi giờ, số tiền và loại tiền tệ, tên đơn vị chấp nhận thanh toán, ảnh chụp thông báo mã `57`/`14`/`Restricted`. Tuyệt đối không gửi toàn bộ số thẻ, mã CVV hoặc mã OTP qua email hay kênh chat không được bảo mật. Nếu nhân viên hỗ trợ xác nhận chính sách thẻ không mở MCC hoặc quốc gia của merchant đó, giải pháp đúng là dùng một thẻ khác có phạm vi cấp phép phù hợp hoặc chuyển sang phương thức thanh toán khác do website chấp nhận.

## Câu hỏi thường gặp

### Bị mã 57 hoặc Restricted thì nên thử thanh toán lại mấy lần?

Bạn chỉ nên dừng ngay sau lần đầu thấy mã lỗi để kiểm tra nguyên nhân, và chỉ thử lại tối đa 1 lần sau khi đã thay đổi cài đặt thẻ hoặc xác nhận lại dữ liệu. Thử liên tiếp nhiều lần trong thời gian ngắn không làm giao dịch đi qua mà chỉ tăng nguy cơ kích hoạt khóa an toàn.

### Tại sao thẻ ảo mới tạo vẫn trả lỗi Decline Code 14?

Có ba khả năng thường gặp: bạn vô tình sao chép thừa dấu cách hoặc sai một chữ số, thẻ vừa tạo nhưng chưa kích hoạt xong ở hệ thống mạng lưới nên cổng thanh toán chưa nhận diện, hoặc gateway của người bán không hỗ trợ dãy BIN của loại thẻ ảo đó và hiển thị nhầm sang mã `14`. Hãy chờ vài phút, nhập tay lại số thẻ và hỏi hỗ trợ đơn vị phát hành kiểm tra lịch sử từ chối theo DE 39.

### Ứng dụng thẻ hiển thị đang hoạt động nhưng trang thanh toán vẫn báo Restricted?

Nhãn `Restricted` có thể do bộ lọc rủi ro của riêng cổng thanh toán hoặc giới hạn theo kênh/quốc gia/MCC áp dụng ngầm ở phía sau dù trạng thái tổng của thẻ vẫn là Active. Bạn cần kiểm tra mục quyền giao dịch quốc tế, lịch sử giao dịch bị từ chối trong ứng dụng và đối chiếu xem thẻ có bị chặn loại giao dịch định kỳ hay nhóm ngành của người bán hay không.

### Đổi IP hoặc dùng VPN có giúp vượt qua mã lỗi 57 hay 14 không?

Không. Mã `14` là lỗi dữ liệu số thẻ hoặc trạng thái tồn tại của thẻ, còn mã `57` đến từ quy tắc cấp phép của đơn vị phát hành đối với loại giao dịch, kênh CNP hoặc mã MCC. Việc đổi địa chỉ IP không sửa được dữ liệu thẻ hay chính sách MCC, thậm chí còn khiến hệ thống chống gian lận đánh dấu bất thường và siết chặt trạng thái `Restricted`.
