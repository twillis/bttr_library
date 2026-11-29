"""What a guest who is not signed in may read: Springfield's published books (bttr_erp docs/guide/public-pages.md).

The operator's rulings of 2026-11-29 (requirements/rulings.md, 'The rest of Frappe's tutorial'): a guest sees a book's
own columns, and a book is not public until a librarian marks it published.
"""
from bttr_erp.public import Public, PublicTable

# A book's own columns, in the order a guest sees them (rulings 2026-11-29).
# Its authors and whether a copy is in wait for bttr_erp to show linked rows and worked-out values to guests.
BOOK_COLUMNS = ("title", "isbn", "genre_uid", "publisher", "description", "cover")

PUBLIC = Public({"book": PublicTable(published="published", columns=BOOK_COLUMNS)})
