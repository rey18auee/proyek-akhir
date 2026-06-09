from flask import Flask, render_template

# Inisialisasi aplikasi Flask
app = Flask(__name__)

# Mengatur rute utama (Halaman Utama Website)
@app.route('/')
def home():
    # Python akan otomatis mencari file ini di dalam folder 'templates'
    return render_template('index.html')

# Menjalankan server lokal Python
if __name__ == '__main__':
    app.run(debug=True, port=5000)