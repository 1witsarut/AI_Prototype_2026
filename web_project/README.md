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
| ข้อมูล JSON | http://localhost:5003/api |

## อัปเดตความคืบหน้า
แก้ `status` ใน `PROJECT["tasks"]` ของ `app.py` เป็น `"done"` / `"doing"` / `"todo"` แล้วรีเฟรชหน้าเว็บ

## โครงสร้าง
```
web_project.py              ข้อมูลโปรเจค + routes
templates/index.html  หน้าโชว์โปรเจค
templates/dashboard.html
static/css, static/js, static/img (รูปสมาชิก)
```
