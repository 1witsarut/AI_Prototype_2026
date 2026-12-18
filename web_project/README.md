# Web Project – PelNavPlan

หน้าโชว์โปรเจค PelNavPlan + Dashboard ความคืบหน้า (Flask · HTML · CSS · JavaScript)

## วิธีรัน
```bash
conda activate project1
python web_project.py
```
| หน้า | URL |
|---|---|
| หน้าโปรเจค | http://localhost:5003/ |
| บอร์ดความคืบหน้า | http://localhost:5003/dashboard |
| รายละเอียด Workflow แต่ละขั้น | http://localhost:5003/workflow/1 – /workflow/6 |
| ข้อมูล JSON | http://localhost:5003/api |

## อัปเดตความคืบหน้า
แก้ `status` ใน `PROJECT["tasks"]` ของ `web_project.py` เป็น `"done"` / `"doing"` / `"todo"` และแก้วันที่ `start` / `end` (รูปแบบ YYYY-MM-DD) แล้วรีเฟรชหน้าเว็บ ตัวเลข % และ Gantt chart จะคำนวณใหม่เอง

ผลงานการแข่งขันแก้ได้ที่ `SHOWCASE["achievements"]` (ช่องที่เขียนว่า "รอข้อมูล" จะขึ้นป้ายสีแดงบนเว็บ)

## โครงสร้าง
```
web_project.py              ข้อมูลโปรเจค + routes
templates/index.html      หน้าโชว์โปรเจค (ทีม, abstract, progress, workflow, ผลงาน)
templates/workflow.html   หน้ารายละเอียดของแต่ละขั้น workflow
templates/dashboard.html  Progress dashboard + Gantt chart
static/css/site.css, static/js/site.js           หน้าโปรเจค
static/css/dashboard.css, static/js/dashboard.js Dashboard
static/img/web/           รูปสมาชิกและรูปการแข่งขัน (ย่อขนาดแล้ว)
```
