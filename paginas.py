from flask import Blueprint, render_template

paginas = Blueprint(
    'paginas',
    __name__,
    template_folder='templates'
)

# Rota principal
@paginas.route('/')
def home():

    return render_template(
    'paginas/home.html',
    title='Página Inicial'
    )


