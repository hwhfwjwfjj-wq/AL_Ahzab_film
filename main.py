import json
from pathlib import Path

project = Path("Al-Ahzab-Film")
project.mkdir(exist_ok=True)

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

output = project / "scenes.json"
output.write_text(
    json.dumps(scenes, ensure_ascii=False, indent=4),
    encoding="utf-8"
)

print("تم إنشاء ملف المشاهد بنجاح")
