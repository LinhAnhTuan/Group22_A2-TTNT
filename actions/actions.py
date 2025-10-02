from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker  # type: ignore
from rasa_sdk.executor import CollectingDispatcher  # type: ignore

# Dữ liệu mẫu cho lịch học (sau này có thể thay bằng DB hoặc API)
lich_hoc_data = {
    "cntt": "📚 Ngành CNTT:\n- Thứ 2: Toán rời rạc - P101\n- Thứ 4: Cơ sở dữ liệu - P202\n- Thứ 6: Lập trình Python - P305",
    "su_pham_toan": "📘 Ngành Sư phạm Toán:\n- Thứ 3: Đại số tuyến tính - P201\n- Thứ 5: Giải tích 2 - P203",
    "gd_tieu_hoc": "📗 Ngành Giáo dục Tiểu học:\n- Thứ 2: Tâm lý học - P101\n- Thứ 5: Phương pháp giảng dạy - P205"
}

class ActionLichHoc(Action):
    def name(self) -> Text:
        return "action_lich_hoc"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:
        
        # Lấy entity "nganh" từ tin nhắn
        nganh = next(tracker.get_latest_entity_values("nganh"), None)

        if nganh:
            nganh_key = nganh.lower().replace(" ", "_")
            lich_hoc = lich_hoc_data.get(
                nganh_key,
                "❌ Xin lỗi, hiện chưa có dữ liệu lịch học cho ngành này.\n👉 Bạn vui lòng truy cập: http://daotao.hpu2.edu.vn"
            )
        else:
            lich_hoc = (
                "Bạn muốn xem lịch học của ngành nào?\n"
                "Ví dụ: CNTT, Sư phạm Toán, Giáo dục Tiểu học.\n"
                "Hoặc truy cập trực tiếp: http://daotao.hpu2.edu.vn"
            )

        dispatcher.utter_message(text=lich_hoc)
        return []
