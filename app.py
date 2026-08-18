from flask import Flask, render_template

app = Flask(__name__)

# قائمة مشروبات وإضافات متجر AROMA
MENU = {
    'drinks': [
        {'id': 'classic_nescafe', 'name': 'نسكافيه كلاسيك (بلاك)', 'price': 1500, 'icon': '☕'},
        {'id': 'nescafe_milk', 'name': 'نسكافيه بالحليب', 'price': 2000, 'icon': '🥛'},
        {'id': 'cappuccino', 'name': 'كابتشينو برغوة غنية', 'price': 2500, 'icon': '☕'},
        {'id': 'spanish_latte', 'name': 'سبانيش لاتيه (بارد / حار)', 'price': 3000, 'icon': '🧊'},
        {'id': 'mocha', 'name': 'موكا شوكولاتة', 'price': 2800, 'icon': '🍫'},
    ]
}

@app.route('/')
def home():
    return render_template('index.html', menu=MENU)

if __name__ == '__main__':
    app.run(debug=True, port=5000)