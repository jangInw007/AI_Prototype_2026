from flask import Flask,  flash, redirect, request, render_template, make_response, url_for
import json
import sys

app = Flask(__name__)

@app.route("/")
def helloworld():
    return "Hello, World! Chitlada JangInw"

@app.route("/aiprototype")
def helloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""

# ---------------------------------------------------------------
# ข้อมูล CV (แก้ไขข้อมูลส่วนตัวได้ที่ dictionary นี้ที่เดียว)
# ---------------------------------------------------------------
CV_DATA = {
    "name": "Chitlada JangInw",
    "nickname": "Jubjang",
    "headline": "Graduate Student in Statistics @ Khon Kaen University | AI for Healthcare | Chatbot & RAG Developer",
    "location": "Khon Kaen, Thailand",
    "email": "chitlada.n@kkumail.com",          # TODO: ใส่อีเมลจริง
    "github": "https://github.com/your-username",  # TODO: ใส่ลิงก์จริง
    "connections": "500+",
    "about": (
        "นักศึกษาบัณฑิตศึกษา สาขาสถิติ คณะวิทยาศาสตร์ มหาวิทยาลัยขอนแก่น "
        "สนใจการนำสถิติและปัญญาประดิษฐ์มาประยุกต์ใช้ทางการแพทย์ โดยเฉพาะการพยากรณ์ความเสี่ยงโรคหัวใจและหลอดเลือด "
        "และการพัฒนาแชทบอทแบบ Retrieval-Augmented Generation (RAG) ที่ให้ข้อมูลเฉพาะบุคคล "
        "ปัจจุบันกำลังพัฒนาโครงงาน CardiovasHora และศึกษาเรื่อง Agentic AI สำหรับการตอบคำถามทางชีวการแพทย์"
    ),
    "experience": [
        {
            "title": "Research Project Lead — CardiovasHora",
            "org": "Department of Statistics, Khon Kaen University",
            "period": "2026 – Present",
            "logo": "CH",
            "points": [
                "พัฒนาแพลตฟอร์ม AI พยากรณ์ความเสี่ยงการเสียชีวิตจากโรคหัวใจและหลอดเลือดภายใน 10 ปี ด้วยระดับสาร TMAO ในเลือด",
                "สร้างแชทบอทเฉพาะบุคคลที่ใช้ RAG ค้นคืนข้อมูลจาก PubMed Central",
                "เขียนเล่มโครงงานและข้อเสนอโครงการวิจัย พร้อมปรับแผนการประเมินผลตามข้อเสนอแนะของกรรมการ",
            ],
        },
        {
            "title": "Seminar Presenter",
            "org": "Graduate Seminar (SC654761 / SC664761), KKU",
            "period": "2026",
            "logo": "SM",
            "points": [
                "นำเสนอและเขียนรายงานสัมมนาเรื่อง Med.ai ASK: an agentic system for biomedical question answering (JAMIA, 2026)",
                "สรุปกรอบทฤษฎี งานวิจัยที่เกี่ยวข้อง และผลการทดลอง พร้อมอ้างอิงแบบ APA",
            ],
        },
        {
            "title": "AI Prototype Developer",
            "org": "AI Prototype Course, Department of Statistics, KKU",
            "period": "2026",
            "logo": "AI",
            "points": [
                "พัฒนาเว็บแอปพลิเคชันต้นแบบด้วย Flask, HTML, CSS และ JavaScript",
            ],
        },
    ],
    "education": [
        {
            "school": "Khon Kaen University",
            "degree": "Graduate Studies, Statistics — Faculty of Science",
            "period": "Present",
            "logo": "KKU",
        },
    ],
    "projects": [
        {
            "name": "CardiovasHora",
            "desc": "AI platform + personalized chatbot for 10-year cardiovascular mortality risk using blood TMAO, with RAG over PubMed Central.",
            "tags": ["Python", "Machine Learning", "RAG", "LLM", "Healthcare"],
        },
        {
            "name": "Med.ai ASK Seminar Report",
            "desc": "Review of an agentic system for biomedical question answering — theory, related work and evaluation.",
            "tags": ["Agentic AI", "Biomedical QA", "Literature Review"],
        },
        {
            "name": "My First Flask",
            "desc": "Web prototype built with Flask that serves this CV page.",
            "tags": ["Flask", "HTML", "CSS", "JavaScript"],
        },
    ],
    "skills": [
        {"name": "Statistics & Data Analysis", "endorse": 24},
        {"name": "Python", "endorse": 18},
        {"name": "Machine Learning", "endorse": 15},
        {"name": "Retrieval-Augmented Generation (RAG)", "endorse": 11},
        {"name": "Large Language Models", "endorse": 10},
        {"name": "Flask / Web Development", "endorse": 7},
        {"name": "Academic Writing (Thai & English)", "endorse": 9},
        {"name": "Healthcare Analytics", "endorse": 8},
    ],
    "languages": [
        {"name": "Thai", "level": "Native"},
        {"name": "English", "level": "Professional working proficiency"},
    ],
}

@app.route('/receive_get', methods=['GET'])
def web_service_API_GET():
    msg = request.args.get('msg')
    name = request.args.get('name')
    print(f'the input message from GET is {msg} from {name}.')
    return f'{msg} from {name} received !'

@app.route('/receive_post',methods=['POST']) 
def web_service_API_POST():

    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload) # ทำ json

    print(inmessage)
    
    
    json_data = json.dumps({'y': 'received!'}) # ส่งกลับไปว่าได้รับเเล้ววว
    return json_data

@app.route("/ChitladaCV")
def chitlada_cv():
    return render_template("ChitladaCV.html", cv=CV_DATA)

if __name__ == "__main__":   # run code
    app.run(host='0.0.0.0',debug=True,port=5001)#host='0.0.0.0' = run on internet ,port=5001 (port บน server เหมือนประตู) / localhost รันบนเครื่องเรายังไม่ใช่ internet
