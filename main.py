
import json
from pathlib import Path

PROJECT_DIR = Path("Al-Ahzab-Film")
PROJECT_DIR.mkdir(exist_ok=True)

scenes = [
    {
        "id": 1,
        "title": "اجتماع الأحزاب",
        "duration": 180,
        "description": "اجتماع القبائل والتوجه نحو المدينة"
    },
    {
        "id": 2,
        "title": "وصول الخبر",
        "duration": 240,
        "description": "وصول أخبار تحرك الأحزاب واستعداد المسلمين"
    },
    {
        "id": 3,
        "title": "حفر الخندق",
        "duration": 300,
        "description": "عمل المسلمين في حفر الخندق"
    }
]

output_file = PROJECT_DIR / "scenes.json"

output_file.write_text(
    json.dumps(scenes, ensure_ascii=False, indent=4),
    encoding="utf-8"
)

print("تم تجهيز بيانات مشاهد فيلم الأحزاب بنجاح")
