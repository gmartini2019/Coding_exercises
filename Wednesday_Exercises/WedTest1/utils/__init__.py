async def READ_book(
    book_index, author : str = None, title : str = None, country : str = None, language : str = None, year : int = None, id : int = None
):
    l = READ_book_input()
    l.author = author
    l.title = title
    l.country = country
    l.language = language
    l.year = year

    filters = {}

    filters = {key: value for key, value in {
        "author": l.author,
        "country": l.country,
        "title": l.title,
        "language": l.language,
        "year": l.year,
        "id" : l.id
    }.items() if value is not None}

    book_results = book_index.query(
        query_texts = [""],
        n_results = 100,
        where = filters
    )

    return book_results