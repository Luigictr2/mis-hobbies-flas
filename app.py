from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/hobbies')
def mostrar_hobbies():
    hobbies = ['Leer manga', 'Jugar videojuegos', 'Escribir historias']

    html = '''
    <html>
        <head>
            <title>Mis Hobbies</title>
        </head>
        <body>
            <h1>Lista de mis hobbies</h1>
            <ul>
                {% for hobby in hobbies %}
                    <li>{{ hobby }}</li>
                {% endfor %}
            </ul>
        </body>
    </html>
    '''

    return render_template_string(html, hobbies=hobbies)

if __name__ == '__main__':
    app.run(debug=True)
