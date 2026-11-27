from pathlib import Path
import json

PROJECT = Path("Al-Ahzab-Film")
PROJECT.mkdir(exist_ok=True)

scenes = [
    {
        "number": 1,
        "title": "اجتماع الأحزاب",
        "duration": 180,
        "description": "اجتماع القبائل وتحرك الأحزاب نحو المدينة"
    },
    {
        "number": 2,
        "title": "وصول الخطر",
        "duration": 240,
        "description": "وصول أخبار الأحزاب واستعداد المسلمين"
    },
    {
        "number": 3,
        "title": "حفر الخندق",
        "duration": 300,
        "description": "عمل المسلمين في حفر الخندق"
    },
    {
        "number": 4,
        "title": "حصار المدينة",
        "duration": 300,
        "description": "أحداث الحصار وثبات المسلمين"
    },
    {
        "number": 5,
        "title": "ليالي الخندق",
        "duration": 300,
        "description": "اشتداد الحصار والابتلاء"
    },
    {
        "number": 6,
        "title": "انصراف الأحزاب",
        "duration": 300,
        "description": "انتهاء الحصار وانصراف الأحزاب"
    }
]

with open("scenes.json", "w", encoding="utf-8") as file:
    json.dump(scenes, file, ensure_ascii=False, indent=4)

print("تم تجهيز مخطط فيلم غزوة الأحزاب!")
print("عدد المشاهد:", len(scenes))
