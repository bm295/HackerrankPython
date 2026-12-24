# T2612-30 · Thiết kế và debug ngày 24/12/2026

Đề bài do Codex đưa ra. Khi nhận tên tham số viết sai, runner phải báo lỗi rõ ràng trước khi đọc dữ liệu hoặc chạy game. Người học gửi từng phần, Codex xác nhận phần 1 và 2 trước khi nhận test, chưa đưa lời giải hay mã test.

## Bài gốc do người học gửi

1. Nếu `pairs` và `hypothesis` hợp lệ, `plan()` sẽ dừng ở dòng `base, low, high = SPACE[parameter]`. Vì `BAJIE_SUCTON` không có trong `SPACE`, Python ném `KeyError: 'BAJIE_SUCTON'`. Hàm không bắt lỗi này và cũng không gợi ý tên đúng `BAJIE_SUCTION`.

   Lỗi xảy ra trước khi kiểm tra `value`, đọc `collection.json` hay tạo `manifest`. Nếu `pairs < 1` hoặc `hypothesis` chỉ chứa khoảng trắng, hàm sẽ ném `ValueError` ở bước kiểm tra đầu tiên, trước khi tra tên tham số.

2.

`plan()` nên ném **`ValueError`** vì người gọi truyền một tên tham số không hợp lệ. Thông báo nên nêu rõ tên đã nhập và gợi ý tên đúng:
```plaintext
Unknown parameter 'BAJIE_SUCTON'. Did you mean 'BAJIE_SUCTION'?
```

Kiểm tra tên tham số **ngay sau khi xác thực `pairs` và `hypothesis`**, trước khi truy cập `SPACE[parameter]`, kiểm tra `value` hoặc đọc `collection.json`.

```python
from pathlib import Path
from unittest.mock import patch

import pytest

from your_module import plan


def test_plan_rejects_misspelled_parameter_before_reading_collection(tmp_path: Path):
    with patch.dict(plan.__globals__, {"read": read_mock := __import__(
        "unittest.mock", fromlist=["Mock"]
    ).Mock()}):
        with pytest.raises(ValueError) as error:
            plan(
                collection=tmp_path,
                parameter="BAJIE_SUCTON",
                value=0.5,
                pairs=1,
                hypothesis="Changing suction affects boss damage.",
            )

        assert str(error.value) == (
            "Unknown parameter 'BAJIE_SUCTON'. Did you mean 'BAJIE_SUCTION'?"
        )
        read_mock.assert_not_called()
```

Thay `your_module` bằng tên module chứa `plan`. Test sẽ thất bại với hàm hiện tại vì hàm ném `KeyError` ở `SPACE[parameter]`.

## Đối chiếu và kiểm chứng sau bài gốc

Người học xác định đúng thứ tự kiểm tra, loại lỗi hiện tại và contract mong đợi. Bản test gốc gặp SyntaxError ở `read_mock :=` trong giá trị của dict. Python yêu cầu ngoặc quanh biểu thức gán tại đây. Tên `your_module` cũng cần thay bằng module thực tế.

Codex chuyển test sang unittest theo bộ test hiện có, dùng `patch("compare_bajie_policies.read")` và giá trị hợp lệ 20 để cô lập lỗi tên tham số. Test tái hiện KeyError trước khi sửa. Codex thêm kiểm tra tên trong `plan()` và dùng `get_close_matches` để gợi ý nếu có tên gần giống. Sau sửa, test kiểm tra đúng ValueError, thông báo và việc read chưa được gọi. Lệnh `python -m unittest discover -s game_bot_agent -p "test_bajie*.py"` đạt 33/33. Kiểm tra thêm với BAJIE_SUCTION=20 tạo kế hoạch B đúng. Không chạy gameplay. CLI đã có kiểm tra choices riêng, bài này kiểm tra lời gọi trực tiếp plan().

Bài gốc thể hiện khả năng thiết kế contract và kiểm tra tác dụng phụ. Cần củng cố cú pháp Python và cách mock tại nơi hàm được sử dụng. Kết quả chạy sau sửa là bằng chứng kỹ thuật có AI hỗ trợ, không dùng để chấm năng lực viết code độc lập.
