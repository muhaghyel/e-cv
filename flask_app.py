from flask import Flask, render_template,send_file

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)

@app.route("/")
def datapribadi():
    return render_template("pages/home.html")
    
@app.route("/pendidikan")
def pendidikan():
    return render_template("pages/pendidikan.html")  
    
@app.route("/pengalaman")
def pengalaman():
    return render_template("pages/pengalaman.html")
    
@app.route("/keahlian")
def keahlian():
    return render_template("pages/keahlian.html")
    
@app.route("/kontak")
def kontak():
    return render_template("pages/kontak.html")

@app.route("/dokumen")
def dokumen():
    return render_template("pages/dokumen.html")
    
@app.route("/download-cv-pdf")
def download_cv_pdf():
	lokasi_file = BASE_DIR / "e-cv/dokumen/agil.pdf"
	return send_file(str("dokumen/agil.pdf"), as_attachment=True)
	
@app.route("/download-cv-docx")
def download_cv_docx():
	lokasi_file = BASE_DIR / "e-cv/dokumen/agil.docx"
	return send_file(str("dokumen/agil.docx"), as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
    