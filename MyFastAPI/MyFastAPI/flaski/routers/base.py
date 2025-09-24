from flask import Blueprint, render_template


router = Blueprint('base', __name__, template_folder='templates', static_folder='static')


@router.get('/')
async def home_hand():
    return render_template(
        'index.html',
        title='Home'
    )


@router.get('/about')
async def about_hand():
    return render_template(
        'about.html',
        title='About Us'
    )


books = {
    1: 'puk',
    2: 'koo',
    3: 'popo'
}


@router.get('/books')
async def books_hand():
    return render_template(
        'books.html',
        title='books',
        books=books
    )


@router.get('/book/<int:id>')
async def book_hand(id):
    return render_template(
        'book.html',
        title='book',
        book=books[id]
    )


@router.errorhandler(404)
async def error404(error):
    return 'LOH'
