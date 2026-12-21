# Ghi chú làm việc – Pipe Spool app (cập nhật 11/12/2026)

## Cấu trúc
- spools.json: {pkgs:[...7 gói], items:{"<Contractor No>-SPxx":[pkgIdx, trang(str), mô tả, vật liệu, lưu chất, mối hàn, nghỉ, nối-đính, ảnh, cutlens, ghi chú sơn, sizeMap, zone, ưu tiên, màu, hệ sơn, paintFlag Y/N]}}
- pkgs: 0 ORF-PACKAGE_01, 1 ORF-PACKAGE_02, 2 ORF-PACKAGE_03, 3 TLF-PACKAGE_01, 4 JETTY TRESTLE, 5 TLF-PACKAGE_02, 6 JETTY_OFF_MODULE
- Ảnh: img/orf1, orf2, orf3, … (tên = mã spool.png). Hiện ~4494 spool.
- Số trang = trang trong file tổng của gói (không phải trong file chia nhỏ).

## Quy trình mỗi gói mới (user gửi file ≤100 trang, thứ tự ORF-01,02,03, TLF-01, TLF-02, JETTY TRESTLE, JETTY_OFF_MODULE)
1. ext_pages.py: trích text từng trang (pdftotext raw + -layout) -> data.json (bản vẽ + SPxx theo trang). Quy tắc: mỗi bản vẽ = 1 trang tổng quan + 1 trang/spool theo thứ tự SP; số thật lấy ở khung tên CONTRACTOR NO.
2. cmp_app_vs_pdf.py: so app với PDF (vật liệu, chiều dài, spool thêm/bớt, số trang).
3. cmpold.py + pxd.py (so PDF cũ/mới: token EL, kích thước, và so pixel) -> tìm spool đổi cao độ/kích thước/chiều lắp dù vật tư không đổi. PDF cũ nằm trong uploads (…05-11-26…).
4. mkimg.py: cắt ảnh bản vẽ (bỏ BOM, khung tên, legend); chạy lại cho spool có thay đổi.
5. Chỉ sửa app khi bản vẽ rõ ràng; mâu thuẫn/không chắc -> KHÔNG đổi, ghi vào danh sách xác nhận. Commit có 2 dòng Co-Authored-By/Claude-Session.
6. Sau khi xong TẤT CẢ gói: gửi 1 bản tổng hợp các điểm cần user xác nhận.

## Quy tắc đã chốt
- Spool chỉ có trong Excel mà chưa có bản vẽ PDF: KHÔNG nạp app. Bản vẽ là nguồn cho spool tồn tại/chiều dài; Excel (dbaa62af-ORF.xlsx, 3bfc177d-TLF.xlsx) là nguồn Zone + ưu tiên giao hàng; sơn theo Spec H025-ME-000-SPE-0014 + Coating Schedule, lệch Excel thì báo.
- Phải kiểm tra thêm EL (cao độ) và chiều lắp (côn lệch tâm xoay lên/xuống…) – bản vẽ có thể đổi dù vật tư không đổi.
- Báo cho user: mã spool + số trang (anh tra trên điện thoại). Trả lời tiếng Việt.

## Đã làm
- ORF-01 (726 tr.): commit 255f174: thêm 14 spool, đánh lại trang, sửa 3 chiều dài.
- ORF-02 (934 tr.): số trang đã khớp, không đổi dữ liệu.
- ORF-03 (776 tr.): f272438: đánh lại 174 trang (+9), thêm 210-PW-35037-31 (SP01-03, tr.523-525) và 210-PW-35038-31 (SP01-04, tr.527-530; chưa có mối hàn).
- faa29b3: làm lại ảnh 24 spool có đổi EL/kích thước/revision.
- TLF-01 (866 tr., 148 bản vẽ, 718 spool): cấu trúc + số trang không đổi, không sửa app. Chỉ 6 trang tổng quan đổi (tr.93, 99, 149, 165, 308, 549): thêm ghi chú Rev B 'GEARBOX ORIENTATION U' (BA-3653…BA-3663) và đánh lại số mối hàn/nhãn trên trang tổng quan; các trang spool không đổi. Chờ báo user.
- TLF-02 (1787 tr. master; file mới 892-990 thiếu 1 trang = BD01 của 230-NG-23039-51, trang master 892; trang master > 892 nằm ở file mới trang-1): bản mới là Rev B. Đã sửa 230-NG-14015-51-SP04 (tr.420: 9.709 = 6000+3709) và SP05 (tr.421: 8.510 = 6000+2510); làm lại ảnh 27 spool có khoanh mây (tr.4,14,52,84,194,202,420,421,442,545,552,603,648,693,990,1144,1146,1154,1179,1190,1267,1330,1380,1564,1567,1573,1583). ~41 trang tổng quan thêm ghi chú GEARBOX ORIENTATION (BA-3xxx) và đánh lại số mối hàn. Chờ báo user: mối hàn trên các trang spool đổi số (vd tr.84 mối 09, tr.1144 mối 22, tr.1567 mối 12→18) cần đối chiếu cột mối hàn.

## Chờ user xác nhận (gộp báo cuối)
ORF-01: DI-38002-71-SP07 (tr.50) BOM 0.185M vs cắt 65+100; D-SS002-31-SP01 (tr.28) 562 vs 585; IA vs PA (Excel ghi 11 bản vẽ 210-IA-33001-31…41 là PA; 41 spool app chưa có zone/ưu tiên); 14 spool mới chưa có mối hàn.
ORF-02: 210-LNG-21004-39 (tr.55-57; trang 55 nhãn SP06 nhưng khung tên SP02); 210-NG-21014-39 (tổng quan có SP05, không trang riêng); 210-NG-21104-32 (SP05, SP06 không trang); 210-NG-21016-35 (nhãn chỉ SP01, SP03); 210-NG-22030-34 nhãn đảo (app theo khung tên – giữ); 210-NG-22012-31 (tr.806) chỉ hạng mục hiện trường, không nạp.
ORF-03: 210-PW-35065-34 (Rev B: SP02 8.253M vs app 9194; SP03 nay 848; SP04 = spool 284 cũ + 794; SP04 chưa có; cút carbon vs Excel inox), 210-PW-35065-35 (Rev B: SP01 5.209M, SP02 7.798M, SP03 không còn; app tr.652-654 chưa đổi); 210-PA-33026-31 tổng quan có SP05 không trang; 35037-31-SP03 có thêm mặt bích SW không có trong Excel.
Thay đổi EL: ORF-01 DI-38002/3/4/6-71/72 tăng +20 mm; PW-35065-34-SP01 EL 4530→3530 (đã làm lại ảnh). Hỏi user có muốn thêm cột EL vào app.
Sơn (từ trước): (1) inox không sơn = bọc bảo ôn? (2) màu inox theo Excel (RAL 9010/7004) hay theo tiêu chuẩn (màu hãng)? (3) PW thép carbon: Excel (maker's, I-MT) vs Spec RAL 6024 CS-MT, nghĩa chữ "I"? (4) FG: Excel RAL 6014 (11 spool) vs RAL 9016; (5) màu TRIM "Update later"; (6) ống ≥10" nào bọc bảo ôn một phần. Bảo ôn: 3 spool Excel ghi nửa sơn nhưng bản vẽ không có dấu: 210-FG-21011-32-SP04 (p28), 210-NG-21036-31-SP04 (p264), 230-LNG-23064-52-SP01 (p197).

- JETTY TRESTLE (220 tr., 182 spool): so với bản 31-10-2026: 218/220 trang giống hệt; chỉ 2 trang tổng quan khác (tr.105 170-NG-14005-06: thêm callout F6 G8 B10 có khoanh mây; tr.115 170-NG-14015-01: bỏ các khoanh mây/ký hiệu Rev D). Không đổi dữ liệu app. (11/12/2026)

- JETTY_OFF_MODULE (266 tr. mới vs 258 cũ; 11/12/2026): bản mới Rev A ngày 10/12/2026, thêm 8 trang. Đã đánh lại trang 185/213 spool; thêm 160-D-SS1002-01-SP01 (tr.266), 160-GW-32012-03-SP02 (tr.35), 160-GW-32021-01-SP08 (tr.45), 160-GW-32029-02-SP08 (tr.60) (ống 1" dài 100 mm; chưa có mối hàn); làm lại ảnh tr.26,34,39,55,158. CHƯA thêm 3 spool loại 'phụ kiện rời' SP03 (tr.36, 160-GW-32012-03), SP09 (tr.46, 160-GW-32021-01; tr.61, 160-GW-32029-02) – chưa rõ vật tư (trang tổng quan thêm sockolet 24"x1", nút bịt 1" SCRD, van cổng 1"). Trang tổng quan 33, 37, 52 và spool SP01 của 32012-03 (tr.34), SP02 của 32021-01 (tr.39), SP03 của 32029-02 (tr.55) đổi hình học (thêm sockolet 24"x1", đánh lại mối hàn) – chờ user xác nhận.
- JETTY_OFF_MODULE bổ sung (11/12/2026): 12 file JETTY_REV_001-012 + JETTY-10-12-26.pdf trùng 100% với các trang mới trong gói 266 trang (Rev B ngày 10/12/2026). Đã thêm 3 spool nút bịt 1" (32012-03-SP03 tr.36, 32021-01-SP09 tr.46, 32029-02-SP09 tr.61), thêm sockolet 24"x1" vào mô tả 32012-03-SP01, 32021-01-SP02, 32029-02-SP03. Còn mở: mối hàn của các spool mới/đổi (số mối hàn đánh lại), van cổng 1" (mục 7 BD) không nằm trên trang spool.

## Quét lại mối hàn toàn bộ 7 gói (11/12/2026)
- Yêu cầu của user: đọc lại toàn bộ mối hàn/nối/đính; spool đã đọc và khớp thì bỏ qua, chưa chắc/chưa đọc thì đọc tiếp.
- Cách làm: tools/weldscan.py đọc vector của PDF mới nhất: số mối = chữ cao 14,5pt trong ký hiệu; vòng tròn (đường cong bezier) = S; lục giác = F (kèm ô 'Tack' gần nhất, ghép tham lam theo khoảng cách = K); oval = T; hình thoi = B. tools/weldana.py so với spools.json theo trang (match / READ = app trống mà PDF có mối / diff). tools/montpage.py ghép ảnh trang để xem bằng mắt. Lưu ý: file TLF-PACKAGE_02_1782-1787 thực chất bắt đầu ở trang master 1783 (5 trang).
- Kết quả: khớp hoàn toàn 531/695/577/674/1330/165/197 spool (ORF-01/02/03, TLF-01/02, JETTY TRESTLE, JETTY_OFF_MODULE). Đã đọc bổ sung 28 spool chưa có mối hàn (ORF-01 14, ORF-03 7, JETTY_OFF_MODULE 7) + sửa theo Rev B (xem tools/upd_welds.py).
- Còn mở (chờ user): ORF-01 p196 (210-GW-21023-31-SP01 có 2 mối cùng số 11) và p316 (210-GW-32111-32-SP01: trang vẽ 2 bản, bản trên 02 là mối đính, bản dưới 02 là mối hàn xưởng); ORF-03 Rev B của 210-PW-35065-34/-35 (mối hàn trên PDF khác app: p649 01F,02S,03F; p650 04S,05S,06F; p652 10S,11S; p653 01F,02S,03F,04S,05F; p654 01F,02S,03F); các spool có cờ nghi: 230-LNG-23067-51-SP01 (mối 02), 230-NG-22013-61-SP01/SP02 (03 trùng số), 230-NG-23003-51-SP05 & 23004-51-SP05 (mối 14B), 230-TRIM-D3601_N4-51-SP03 (mối 04).
- 210-GW-32111-32-SP01 (tr.316): user xác nhận 13:05 11/12: bản trên là bản gốc, bản dưới (mũi tên chỉ xuống) là bản sửa đổi -> mối hàn theo bản dưới: 01B,02S,03F (02 từ mối đính thành hàn xưởng, size 8").
- 13:40 11/12/2026: user báo ảnh trong app khác bản vẽ PDF ở 210-PW-35065-34/-35: nguyên nhân là số trang trong app trỏ sang bản vẽ khác (tr.649–654 nay là 35065-32/-33). Đã đánh lại theo Rev B (tools/upd_35065.py): 34-SP01 tr.657, SP02 tr.658 (8.253 = 2253+6000; 04S,05S,06F), SP03 tr.659 (848, cút 90°; 07S,08F), SP04 tr.660 (mới, 284+794, 2 cút 45°; 09S,10S,11S); 35-SP01 tr.662 (5.209 = 248+4961, cút 90° + mặt bích WN; 01B,02S,03S,04S,05F), SP02 tr.663 (7.798 = 1798+6000; 06S,07S,08S); 35-SP03 không còn trong bản vẽ -> đã xóa khỏi app. Ảnh làm lại. tools/chk_titles.py: kiểm tra số bản vẽ (DWG NO) trên trang PDF = mã spool trong app: 4296/4501 khớp; 205 spool TLF-02 tr.1280–1529 không có lớp chữ nên không kiểm được bằng text (đã khớp số mối hàn).
- 230-LNG-23067-51-SP01 (tr.347): user chỉ vị trí mối 02 = chỗ ống <1> (411) nối vào cút (dim 487 = 411 + 76 cút); 03 = cút nối ống <2> (161; dim 237 = 161 + 76). Đã bỏ cờ nghi, mối hàn giữ 01F,02S,03S,04F.
- 230-NG-22013-61-SP01/SP02 (tr.618, 619): user xác nhận mối 03 là 1 mối hàn công trường nối SP01 và SP02 (hiện trên cả hai trang), không phải trùng số. BD01 tr.617 chỉ có 1 mối 03. Đã bỏ cờ nghi và dấu !.
- 14:20 11/12/2026: đã xác định vị trí các mối còn cờ nghi: 230-NG-23003-51-SP05 và 23004-51-SP05 mối 14B = mối bu lông ở mặt bích WN đầu cuối nối thiết bị (CONN. TO PK-2301_N2; trên BD01 14 là mối cuối cùng của dây); 230-TRIM-D3601_N4-51-SP03 mối 04 = ống 735 nối cút (kích thước 811 = 735 + 76). Đã bỏ cờ nghi; không còn spool nào mang cờ nghi.

## Sơn theo "Hướng dẫn thi công sơn cho công nhân" (Word 11/11/2026) - 11/12/2026
- Quy tắc ưu tiên sơn: (1) file Word HD thi công sơn (sơn thay thế vì chủ đầu tư không mua được sơn chuẩn ở VN) > (2) Spec H025-ME-000-SPE-0014 Rev J + Coating Schedule > (3) Excel (do người khác tổng hợp, có thể thiếu/chưa chuẩn). Spool đã giao vẫn sơn theo tiêu chuẩn, cập nhật như spool khác.
- Word: CS-MT (thép đen không bọc) Zinky-25 70 + Hi-Pon 30-02 200 + Hi-Pon 50-01 50 = 320µm; I-MT (có bọc) Zinky-25 75 + 30-02 125 + 30-02 100 = 300µm, màu xám maker's; TBC (inox 316) 1 lớp Hi-Pon 300 CUI ~100µm (tối đa 250). Màu CS-MT: LNG/NG/FG/D = RAL 9016; NI = 7038; IA/PA = 5012; GW = 4008; DI = 8002; chữa cháy = 3000. TBC: trắng RAL 9010 (LNG, NG, FG, D, quy trình), xám RAL 7004 (NI). Chừa 30 mm hai đầu không sơn, mặt gương bích không sơn. Hệ sơn LO của inox "đặc biệt, cần xác nhận".
- Đã áp: 11 spool FG CS-MT RAL 6014 -> 9016 (210-FG-21002-32..35, 21010-32); 2 spool TRIM-E2102_T4-31 I-MT 9016 -> maker's; 3 spool NG inox thiếu hệ sơn (21007-31-SP01 -> không sơn; 230-NG-15001-55-SP06/07 -> TBC 9010); 525 spool chưa có dữ liệu Excel được điền hệ/màu/cờ sơn theo mã lưu chất (carbon: CS-MT; PW = I-MT như các spool PW khác; inox sơn: TBC 9010, NI 7004; inox "không sơn" giữ Không sơn); Zone/ưu tiên để trống (Excel không có).
- Còn để nguyên, cần xác nhận: 5 spool LO inox (RAL 8002 sơn 2 lớp), 3 spool FG inox "chưa xác định" (210-FG-21011-31-SP01..03), 34 spool TRIM carbon CS-MT RAL 9016 (Word không có TRIM).
- 11/12 14:55 (Quy-san xác nhận): 3 spool FG inox 210-FG-21011-31-SP01..03 -> TBC RAL 9010 có sơn; 210-TRIM-E2101A_S3/S4-31-SP01 -> CS-MT RAL 9016; 5 spool LO inox giữ RAL 8002 sơn 2 lớp theo Gas Entec; 23 spool "chưa xác định sơn hay không" -> theo cột Paint của Excel (Yes = Sơn, '-' = Không sơn, 1 nửa cây = một nửa sơn). Nguyên tắc: nội dung cần xác nhận sơn/không sơn thì dựa Excel; Word không nói khác thì giữ theo Gas Entec.
- 11/12 15:40 Bảo ôn: ký hiệu bảo ôn trên bản vẽ = nét đứt liên tục dọc ống + ô "INSUL" (loại PP/IC/H/N, kích thước đoạn bọc), CHỈ có trên trang BD01 (67 trang, ~55 bản vẽ), trang spool lẻ không có. Spec 3.4.1: inox bọc nhiệt vận hành <50°C không sơn; >50°C hoặc không bọc -> TBC. PP/H = nóng -> inox vẫn sơn TBC; IC = lạnh -> không sơn. "INSUL N" (741 ORF-02, 882 ORF-02) không giải thích được. Bảo ôn do đơn vị khác làm, Tamada không có quy cách bảo ôn.
- Sửa ghi chú sơn theo Excel (cột Paint): 246 spool inox ghi "Không sơn (theo mã lưu chất)" nhưng Excel Yes -> "Sơn (theo Excel)" (+210-NG-21007-31-SP01 đổi sang TBC 9010 có sơn); 41 spool TRIM inox Excel '-' -> "Không sơn (theo Excel)". Giữ nguyên 8 spool ghi tay "Sơn" mà Excel No, 7 spool ghi tay "Không sơn" mà Excel Yes (ghi tay của Anh ưu tiên).

## 21/12/2026 - Rev B từ phòng thiết kế
- 210-IA-33001-31-SP05 (ORF-01 p434): kích thước 684 -> 648 (tổng cắt 1644 không đổi)
- 210-LNG-21004-39-SP01 (ORF-02 p55): nhãn bản vẽ sửa SP06 -> SP01 (đã đóng ghi chú cũ), dữ liệu không đổi
- 210-NG-21009-32-SP02 (ORF-02 p336): mối 08 F -> S (size 6" giả định theo ống chính)
- 230-NG-22014-52-SP01 (TLF-02 p637): mối 03 và 06 S -> K
