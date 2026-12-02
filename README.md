# Day 20 · Xưởng nhãn video Road/SVM

> AI20K K5 · L2–L3 · Buổi thực hành 14:00–18:00 · nhóm 4–5 người

Dựng một quy trình gán nhãn hoàn chỉnh trên video lái xe: **pre-label → gán độc lập → đo đồng thuận → xử lý ca khó → cập nhật guideline có kiểm duyệt → QA → quyết định ✓ Release / ⏸ Hold / ↻ Rework**.
Chỉ gán **phần tử đường** (làn, lề, vạch dừng, vạch qua đường, vùng lái, mũi tên, chữ trên đường, đèn, biển). Không gán xe hay người.

Repo cung cấp script đo (chỉ dùng thư viện chuẩn Python), template nộp bài và nhãn CVAT. Clip không nằm trong repo: coach upload pool clip để tải trước buổi, và session code công bố đầu buổi quyết định nhóm gán clip nào ([data/README.md](data/README.md)).

## Chuẩn bị (5 phút, trước buổi)

Cần Python 3.10+. Không cần cài gói nào.

**macOS / Linux**

```bash
git clone <URL repo này> day20 && cd day20
python3 check_setup.py
python3 scripts/selftest.py
```

**Windows (PowerShell)**

```powershell
git clone <URL repo này> day20; cd day20
py check_setup.py
py scripts\selftest.py
```

Thấy `Selftest xanh` là máy sẵn sàng. Có `make` thì dùng `make setup`, `make selftest`, `make test`.

Tải pool clip coach đã upload vào `data/clips/` (xem [data/README.md](data/README.md)). Chưa cần biết clip nào sẽ gán.

## Đầu buổi: phân clip theo session code

Coach đọc session code lúc bắt đầu buổi (không công bố trước). Mỗi nhóm chạy:

```bash
python3 -m svmlab.session assign --team N03 --code <SESSION_CODE> --pool data/clips --out submission/session.md
```

`submission/session.md` ghi mã phiên dạng băm (không lộ session code) và clip nhóm phải gán. Chỉ export từ các clip này được chấm.

## Luồng buổi lab

```mermaid
flowchart LR
  T1[Task 1<br/>Guideline v0] --> T2[Task 2<br/>Pre-label]
  T2 --> T3[Task 3<br/>Round 1 gán độc lập]
  T3 --> T4[Task 4<br/>IAA v0]
  T4 --> T5[Task 5<br/>Triage, form, v1]
  T5 --> T6[Task 6<br/>Round 2, QA, quyết định]
  T6 --> T7[Task 7<br/>Present 5 slide]
```

Chi tiết từng task, vai và khuôn quy tắc: [lab/AGENTS.md](lab/AGENTS.md).

> **Quy tắc buổi**
> 1. Mọi quyết định về quy tắc phải ghi lại.
> 2. Không sửa guideline miệng: mọi thay đổi đi qua form đề xuất (−5 điểm nếu bỏ qua).
> 3. Mọi chỉ số phải có số liệu, không "khoảng" (−5 điểm mỗi kết luận không số, tối đa −10).

## Script theo task

Thử ngay trên clip tổng hợp: `python3 -m svmlab.synthetic --out data/synthetic` (dữ liệu giả, có đáp án biết trước).

| Task | Lệnh | Ra |
|---|---|---|
| 0 Phân clip | `python3 -m svmlab.session assign --team N03 --code <SESSION_CODE> --pool data/clips --out submission/session.md` | overlap clip + 6 clip riêng + 2 stretch của nhóm |
| 2 Pre-label | `python3 -m svmlab.prelabel_acceptance --prelabel data/synthetic/demo_clip01_model.xml --corrected data/synthetic/demo_clip01_gold.xml --model "tên model" --out prelabel_report.md` | accept / edit / delete / missed theo track |
| 3 Kiểm track | `python3 -m svmlab.check_tracks data/synthetic/demo_clip01_binh.xml` | ứng viên QCV-21…24 (reviewer xác nhận trong CVAT) |
| 4 IAA | `python3 -m svmlab.iaa_video data/synthetic/demo_clip01_an.xml data/synthetic/demo_clip01_binh.xml data/synthetic/demo_clip01_chi.xml --out iaa_v0.md` | F1, độ lệch polyline, kappa, α (CI 95%), ID switch, flicker |
| 6 So gold + quyết định | `python3 -m svmlab.gold_compare --gold data/synthetic/demo_clip01_gold.xml data/synthetic/demo_clip01_an.xml --qc data/synthetic/qc2_sheet.csv --out gold_report.md` | F1 so team-gold, điểm F1 /15, quyết định |

Mỗi lệnh có `--help`. Thêm `--json file.json` để lấy số liệu thô.

> **ID track sau khi export:** CVAT đánh lại ID track từ 0 mỗi lần export, nên ID trong file pre-label gốc và trong file export khác nhau. Script ghép track theo vị trí và lớp, không theo ID, nên số đếm không đổi. Giao diện CVAT lại đánh số từ 1: sau khi tải lại trang, **số trên giao diện = ID trong file export + 1** (track `#3` trong file hiện là `4` trên giao diện). Sau khi thêm hoặc xóa object mà chưa tải lại trang, hai số có thể lệch hơn nữa. Khi ghi track vào báo cáo, Phiếu QC 2 hay CR form, dùng ID trong **file export** đang nộp và luôn kèm lớp và frame (vd. `#3 traffic_sign f15`) để người khác tìm lại trong CVAT.
>
> ![Sidebar CVAT đánh số track 1–6, file export ghi track id 0–5 theo cùng thứ tự](docs/img/cvat-ui-vs-export-track-id.png)

### Đọc chỉ số

| Chỉ số | Ngưỡng |
|---|---|
| F1 theo lớp | khớp khi IoU ≥ 0,5 (Hungarian); polyline ghép theo độ lệch ≤ 20 px |
| Độ lệch polyline | ≤ 5 px là đạt (quy ước Day 11) |
| Cohen's kappa | ≥ 0,8 tốt · < 0,6 cần sửa quy tắc |
| Krippendorff α | ≥ 0,800 tin dùng · 0,667–0,800 chỉ thăm dò · < 0,667 không dùng |
| ID switch | tách một track = 1, tráo hai track = 2; so giữa clip bằng ID switch / 100 track-frame |
| Flicker | số lần đổi thuộc tính không thật (nhấp nháy 1 frame = 2 lần đổi) |

### Quy tắc quyết định (áp theo thứ tự)

1. ≥ 1 lỗi nặng → **↻ Rework**
2. Mẫu < 60 nhãn → **kiểm thêm**
3. Lỗi chính > 5% số nhãn kiểm → **↻ Rework**
4. Còn ca mơ hồ chờ duyệt → **⏸ Hold**
5. Còn lại → **✓ Release**

Ví dụ: 62 nhãn, 0 nặng, 4 lỗi chính → 6,5% > 5% → ↻ Rework.

## Nhãn CVAT

Dán [cvat/labels.json](cvat/labels.json) vào CVAT: Project → Labels → Raw. Export: **CVAT for video 1.1**, tên file `team_clip_annotator.xml`.
Hỗ trợ phân biệt màu: Settings (F2) → Workspace → Always show object details, tích Label và Attributes để màu đèn hiện thành chữ.

## Chấm điểm

100 điểm: Guideline 12 · Đồng thuận 13 · Edge case và form 15 · QA và quyết định 15 · Kết quả nhãn 25 · Slide 10 · Exit ticket + retro 10. Điểm cộng present tối đa +10. Chi tiết: [Rubric.md](Rubric.md). Cách nộp: [SUBMISSION.md](SUBMISSION.md).

## Cấu trúc repo

```text
svmlab/            script đo và tiện ích (thư viện chuẩn)
scripts/selftest.py  chạy mọi script trên clip tổng hợp có đáp án
tests/             unit test (python3 -m unittest discover -s tests -t .)
cvat/labels.json   nhãn Road v2.0 cho CVAT (sinh từ svmlab/taxonomy.py)
templates/         guideline, changelog, edge case, CR form, Phiếu QC 2, memo, thẻ metadata clip
lab/AGENTS.md      tóm tắt nhiệm vụ buổi lab
data/              không chứa clip; xem data/README.md
```

## Gỡ lỗi

<details>
<summary><code>python3: command not found</code> (Windows)</summary>

Dùng `py` thay cho `python3`, hoặc cài lại Python và tích "Add python.exe to PATH".
</details>

<details>
<summary><code>[LỖI] ... đây là CVAT for images; bài này cần xuất CVAT for video 1.1</code></summary>

Export lại từ CVAT, chọn đúng định dạng **CVAT for video 1.1** (không phải "CVAT for images"). Task phải tạo dạng video để có track.
</details>

<details>
<summary>Đồng thuận rất cao nhưng edit = 0</summary>

Cả nhóm có thể cùng giữ lỗi của pre-label. Mở xem từng track trước khi tin số liệu.
</details>

<details>
<summary>Lớp lạ hoặc lớp xe/người trong báo cáo check_tracks</summary>

Bài chỉ gán phần tử đường. Xóa track xe/người và kiểm lại nhãn project với `cvat/labels.json`.
</details>

## Dữ liệu và quyền riêng tư

Không commit clip, ảnh có khuôn mặt hoặc biển số rõ, hay thông tin cá nhân. Xem [data/README.md](data/README.md).
