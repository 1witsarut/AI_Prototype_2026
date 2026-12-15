from flask import Flask,  flash, redirect, request, render_template, make_response, url_for, jsonify
import json
import sys

app = Flask(__name__)
app.json.ensure_ascii = False  # ให้ /WitsarutCV/api แสดงภาษาไทยอ่านได้

@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Witsarut"

@app.route("/aiprototype")  #บอกว่าเรียกใช้ web ไหน
def hellokku():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""


# ---------------------------------------------------------------
#  ข้อมูล CV (แก้ไข/เพิ่มข้อมูลได้ที่นี่ หน้าเว็บจะเปลี่ยนตามอัตโนมัติ)
# ---------------------------------------------------------------
CV_DATA = {
    "name_th": "วิศรุต แสนบึง",
    "name_en": "Witsarut Saenbueng",
    "initials": "WS",
    "headline": "Statistics & Data Science Student (SIDS) @ Khon Kaen University | "
                "Medical Image Data · Computer Vision · Python",
    "location": "Khon Kaen, Thailand",
    "university": "Khon Kaen University",
    "connections": "150+",
    # TODO: ใส่ข้อมูลติดต่อจริงของตัวเอง
    "contact": {
        "email": "your.email@kkumail.com",
        "linkedin": "linkedin.com/in/your-profile",
        "github": "github.com/your-username",
    },
    "open_to": ["Internship – Data Science", "Internship – Data Analyst", "Research Assistant"],
    "about": (
        "นักศึกษาปริญญาตรี สาขาวิชาสถิติ คณะวิทยาศาสตร์ มหาวิทยาลัยขอนแก่น วิชาเอก SIDS "
        "สนใจการนำสถิติและวิทยาการข้อมูลไปใช้กับงานด้านการแพทย์ "
        "ปัจจุบันทำโครงงาน PelNavPlan ระบบช่วยวางแผนและนำทางการผ่าตัดกระดูกเชิงกราน "
        "ร่วมกับโรงพยาบาลขอนแก่น ดูแลตั้งแต่การเตรียมและทำความสะอาดข้อมูลภาพ X-ray และ Fluoroscopy "
        "การจัดการ annotation ใน CVAT ไปจนถึงการพัฒนาเว็บสำหรับให้แพทย์มาร์กจุดเพื่อวัดความแม่นยำของระบบ (TRE)"
    ),
    "experience": [
        {
            "title": "Student Researcher – PelNavPlan",
            "org": "Khon Kaen Hospital × Department of Statistics, KKU",
            "type": "Senior Project",
            "period": "2025 – Present",
            "logo": "PN",
            "points": [
                "พัฒนาระบบช่วยวางแผนและนำทางการผ่าตัดกระดูกเชิงกราน (pelvic surgery image registration)",
                "จัดเตรียมข้อมูลภาพ X-ray / Fluoroscopy รายเคส: export COCO 1.0 จาก CVAT และจัดโครงสร้างโฟลเดอร์ข้อมูล",
                "ทำความสะอาดข้อมูล ปิดชื่อและ HN ผู้ป่วยบนภาพเพื่อปกป้องข้อมูลส่วนบุคคล",
                "แบ่งข้อมูล 200 รายสำหรับพัฒนาโมเดล และ 70 รายสำหรับทดสอบ",
                "รับผิดชอบส่วนวิธีดำเนินการวิจัยและทฤษฎี/งานวิจัยที่เกี่ยวข้องในเล่มโครงงาน",
            ],
            "skills": ["CVAT", "COCO Format", "Data Cleaning", "Research Methodology"],
        },
        {
            "title": "Web Developer – Keypoint Marking Tool",
            "org": "PelNavPlan Project",
            "type": "Project",
            "period": "2026",
            "logo": "KP",
            "points": [
                "พัฒนาเว็บให้แพทย์มาร์กจุดคู่กันบนภาพ X-ray และ Fluoroscopy เพื่อวัดค่า Target Registration Error (TRE)",
                "ออกแบบให้แพทย์ใช้งานบน iPad ได้ง่าย แยกงานรายเคส เลือกทำและย้อนกลับแก้ไขได้",
                "ติดตั้งบนเซิร์ฟเวอร์แล็บ แพทย์เข้าใช้งานผ่าน VPN ของมหาวิทยาลัย",
            ],
            "skills": ["Web Development", "Python", "Medical Imaging"],
        },
    ],
    "education": [
        {
            "school": "Khon Kaen University",
            "degree": "Bachelor of Science – Statistics (SIDS major)",
            "detail": "คณะวิทยาศาสตร์ สาขาวิชาสถิติ",
            "period": "2023 – Present",
            "logo": "KKU",
        }
    ],
    "projects": [
        {
            "name": "PelNavPlan",
            "desc": "ระบบช่วยวางแผนและนำทางการผ่าตัดกระดูกเชิงกราน ด้วย image registration ระหว่างภาพ X-ray และ Fluoroscopy",
            "tags": ["Image Registration", "Deep Learning", "Medical AI"],
        },
        {
            "name": "Keypoint Marking Web App",
            "desc": "เว็บสำหรับแพทย์มาร์กจุดอ้างอิงบนกระดูกเชิงกราน/acetabulum เพื่อประเมินความแม่นยำของระบบ",
            "tags": ["Web App", "TRE", "Evaluation"],
        },
        {
            "name": "AI Prototype (Flask)",
            "desc": "เว็บต้นแบบด้วย Flask ในรายวิชา AI Prototype ภาควิชาสถิติ มข.",
            "tags": ["Flask", "HTML", "CSS", "JavaScript"],
        },
    ],
    "skills": [
        {"name": "Statistics & Hypothesis Testing", "endorse": 12},
        {"name": "Python", "endorse": 10},
        {"name": "SPSS", "endorse": 8},
        {"name": "Data Cleaning & Preparation", "endorse": 9},
        {"name": "CVAT / Image Annotation", "endorse": 7},
        {"name": "Computer Vision", "endorse": 6},
        {"name": "Flask", "endorse": 5},
        {"name": "HTML / CSS / JavaScript", "endorse": 5},
        {"name": "Canva", "endorse": 4},
    ],
    "certifications": [
        {"name": "ผ่านการรับรองจริยธรรมการวิจัยในมนุษย์ (โครงงาน PelNavPlan)", "issuer": "Khon Kaen University"},
    ],
    "languages": [
        {"name": "Thai", "level": "Native"},
        {"name": "English", "level": "Professional working proficiency"},
    ],
}


@app.route("/WitsarutCV")  # หน้า CV สไตล์ LinkedIn
def witsarut_cv():
    return render_template("witsarutcv.html", cv=CV_DATA)


@app.route("/WitsarutCV/api")  # ส่งข้อมูล CV เป็น JSON (ให้ JavaScript หรือคนอื่นเรียกใช้ได้)
def witsarut_cv_api():
    return jsonify(CV_DATA)


if __name__ == "__main__":   # run code
    app.run(host='0.0.0.0',debug=True,port=5003)#host='0.0.0.0' = run on internet ,port=5001
