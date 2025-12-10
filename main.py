from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route('/')
def home():
    hero_img = url_for('static', filename='images/cloth-hero.jpg')
    social_links = [
        ("Instagram", "https://instagram.com/", "#E1306C", "fab fa-instagram"),
        ("Facebook", "https://facebook.com/", "#1877F2", "fab fa-facebook"),
        ("YouTube", "https://youtube.com/", "#FF0000", "fab fa-youtube"),
        ("WhatsApp", "https://wa.me/919876543210", "#25D366", "fab fa-whatsapp")
    ]
    return render_template('index.html', hero_image=hero_img, social_links=social_links)

@app.route('/collection')
def collection():
    return render_template('collection.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
