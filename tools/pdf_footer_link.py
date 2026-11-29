"""Подвал modus-operandi/book.pdf: ссылка «Будущий Мир» -> https://imyavel.github.io/ вместо BNEIADAM.COM.

ТЗ: tz/01_pdf_footer.md. Книга — PDF из Google Docs (Skia/PDF). На каждой странице, кроме обложки, подвал:
  2020 - 2022 © Зеир Арихович Анпин, Сайт “Будущий Мир” BNEIADAM.COM
Скрипт правит потоки содержимого напрямую, глифы и встроенные шрифты остаются родными:
  1. буквы «Будущий Мир» (без кавычек) перекрашиваются в #1155cc (цвет ссылки «Зеир Арихович Анпин»):
     перед блоком «Б» ставится синий цвет, перед закрывающей кавычкой ” (в том же BT) — снова чёрный;
  2. удаляются текстовые блоки «BNEIADAM.COM» и пробел-конец абзаца после него (пробел после ” остаётся
     концом строки, как в исходных строках Google Docs);
  3. линия-подчёркивание BNEIADAM.COM (x 396–475 pt) заменяется линией под «Будущий Мир» (x 322–389 pt) —
     тот же блок, цвет, толщина и y, что у подчёркивания «Зеир Арихович Анпин»; концы, как у Google Docs,
     округлены до целого pt от краёв глифов (321.58 и 388.59);
  4. аннотация-ссылка https://bneiadam.com подвала получает URI https://imyavel.github.io/ и Rect по словам
     «Будущий Мир» (y — тот же, что был).
Ссылки на bneiadam.com в теле текста не трогаются. Любое расхождение с ожидаемой раскладкой подвала — ошибка
(страница не правится молча).

Запуск: python tools/pdf_footer_link.py [вход.pdf] [выход.pdf]   (по умолчанию оба — modus-operandi/book.pdf)
"""
import os
import re
import sys
import tempfile

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_PDF = os.path.join(ROOT, "modus-operandi", "book.pdf")

OLD_URI = "https://bneiadam.com"
NEW_URI = "https://imyavel.github.io/"

BLUE = ".0667 .3333 .8 RG .0667 .3333 .8 rg\n"
BLACK = "0 0 0 RG 0 0 0 rg\n"

# «Б» (TimesNewRomanPS-BoldItalicMT) — первая буква «Будущий Мир», сразу после открывающей кавычки “.
B_BLOCK = ("BT\n/F26 14.666667 Tf\n1 0 0 -1 342.95734 .62304592 Tm\n"
           "48.026413 -13.0696621 Td <023B> Tj\nET\n")
# «ир”»: перед ” возвращаем чёрный цвет внутри того же текстового объекта.
IR_QUOTE_OLD = ("BT\n/F22 14.666667 Tf\n1 0 0 -1 342.95734 .62304592 Tm\n"
                "122.194397 -13.0696621 Td <0262> Tj\n7.8433838 0 Td <026A> Tj\n7.328125 0 Td <00B4> Tj\nET\n")
IR_QUOTE_NEW = IR_QUOTE_OLD.replace("7.328125 0 Td <00B4> Tj\n", BLACK + "7.328125 0 Td <00B4> Tj\n")
# « BNEIADAM.COM» (синий, 10 pt) и чёрный пробел-конец абзаца после него.
BNEIADAM_RUN = (BLUE +
                "BT\n/F27 13.333333 Tf\n1 0 0 -1 490.49243 1.8111982 Tm\n0 -11.8815098 Td <0025> Tj\nET\n"
                "BT\n/F22 13.333333 Tf\n1 0 0 -1 490.49243 1.8111982 Tm\n8.8897552 -11.8815098 Td <0031> Tj\n"
                "9.6251526 0 Td <0028> Tj\n8.1413574 0 Td <002C> Tj\nET\n"
                "BT\n/F27 13.333333 Tf\n1 0 0 -1 490.49243 1.8111982 Tm\n31.094635 -11.8815098 Td <0024> Tj\nET\n"
                "BT\n/F22 13.333333 Tf\n1 0 0 -1 490.49243 1.8111982 Tm\n40.719788 -11.8815098 Td <0027> Tj\n"
                "9.6251526 0 Td <0024> Tj\n9.6251526 0 Td <0030> Tj\n11.8508453 0 Td <0011> Tj\n"
                "3.3320313 0 Td <0026> Tj\n8.8897552 0 Td <0032> Tj\n9.6251526 0 Td <0030> Tj\nET\n" +
                BLACK +
                "BT\n/F22 13.333333 Tf\n1 0 0 -1 596.01117 1.8111982 Tm\n0 -11.8815098 Td <0003> Tj\nET\n")
# Блок подчёркиваний подвала: «Зеир Арихович Анпин» (187–286 pt) и BNEIADAM.COM (396–475 pt).
UNDERLINE_RE = re.compile(
    r"(0 770\.25 595\.5 72 re\nW\* n\nq\n\.75 0 0 \.75 28\.346458 [\d.]+ cm\n"
    r"\.0667 \.3333 \.8 RG \.0667 \.3333 \.8 rg\n/G23 gs\n(?:EMC\n)?"
    r"211\.53806 15\.6758595 m\n343\.53806 15\.6758595 l\nS\n)"
    r"490\.20471 15\.6758595 m\n595\.53809 15\.6758595 l\nS\n"
    r"(Q\nQ\n)")
# Подчёркивание «Будущий Мир»: x_pt = 28.346458 + 0.75 * x; 322 pt -> 391.53806, 389 pt -> 480.87139.
UNDERLINE_NEW = r"\g<1>391.53806 15.6758595 m\n480.87139 15.6758595 l\nS\n\g<2>"

# Края слов «Будущий Мир» в pt (по матрице подвала: cm .75 0 0 .75 28.346458, Tm x 342.95734).
# Рамки соседних кавычек “ ” из-за округления ширин глифов заходят на буквы на ~0.005 pt, поэтому Rect
# сужен на 0.01 pt с каждой стороны: так в него попадают ровно слова «Будущий Мир», без кавычек.
INSET = 0.01
X0 = 28.346458 + 0.75 * (342.95734 + 48.026413) + INSET                           # левый край «Б»
X1 = 28.346458 + 0.75 * (342.95734 + 122.194397 + 7.8433838 + 7.328125) - INSET   # правый край «р» = начало ”


def fix_stream(s):
    """Возвращает исправленный поток или None, если на странице нет подвала с BNEIADAM.COM."""
    counts = (s.count(B_BLOCK), s.count(IR_QUOTE_OLD), s.count(BNEIADAM_RUN), len(UNDERLINE_RE.findall(s)))
    if counts == (0, 0, 0, 0):
        return None
    if counts == (1, 0, 0, 0) and BLUE + B_BLOCK in s and IR_QUOTE_NEW in s:
        raise ValueError("подвал уже преобразован")
    if counts != (1, 1, 1, 1):
        raise ValueError(f"нестандартная раскладка подвала (Б, ир”, BNEIADAM, линия) = {counts}")
    s = s.replace(B_BLOCK, BLUE + B_BLOCK)
    s = s.replace(IR_QUOTE_OLD, IR_QUOTE_NEW)
    s = s.replace(BNEIADAM_RUN, "")
    return UNDERLINE_RE.sub(UNDERLINE_NEW, s)


def fix_link(doc, page):
    links = [l for l in page.get_links()
             if l["kind"] == pymupdf.LINK_URI and l.get("uri") == OLD_URI and l["from"].y0 > 790]
    if len(links) != 1:
        raise ValueError(f"ожидалась 1 ссылка {OLD_URI} в подвале, найдено {len(links)}")
    xref = links[0]["xref"]
    kind, rect = doc.xref_get_key(xref, "Rect")
    _, y0, _, y1 = rect.strip("[] ").split()
    doc.xref_set_key(xref, "Rect", f"[{X0:.5f} {y0} {X1:.5f} {y1}]")
    doc.xref_set_key(xref, "A/URI", pymupdf.get_pdf_str(NEW_URI))


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PDF
    dst = sys.argv[2] if len(sys.argv) > 2 else src
    doc = pymupdf.open(src)
    meta = dict(doc.metadata)
    fixed, skipped = [], []
    for page in doc:
        xrefs = page.get_contents()
        if len(xrefs) != 1:
            raise SystemExit(f"стр. {page.number}: потоков содержимого {len(xrefs)}, ожидался 1")
        try:
            new = fix_stream(doc.xref_stream(xrefs[0]).decode("latin-1"))
            if new is None:
                skipped.append(page.number)
                continue
            doc.update_stream(xrefs[0], new.encode("latin-1"))
            fix_link(doc, page)
        except ValueError as e:
            raise SystemExit(f"стр. {page.number}: {e}")
        fixed.append(page.number)
    if not fixed:
        raise SystemExit("подвал с BNEIADAM.COM не найден ни на одной странице — файл уже преобразован?")
    assert doc.metadata == meta
    fd, tmp = tempfile.mkstemp(suffix=".pdf", dir=os.path.dirname(os.path.abspath(dst)))
    os.close(fd)
    try:
        doc.save(tmp, garbage=0, deflate=False)
        doc.close()
        os.replace(tmp, dst)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    print(f"исправлено страниц: {len(fixed)} (индексы {fixed[0]}–{fixed[-1]}); без подвала: {skipped}")
    print(f"записано: {dst} ({os.path.getsize(dst)} байт)")


if __name__ == "__main__":
    main()
