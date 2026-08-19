"""build_webpage.py  -  puts panel.html inside webpage.h

panel.html is the real page: open it in your browser to see the design.
webpage.h is only a copy of it written as C text, because that is what
the ESP32 sends to the browser.

Run it after every change of panel.html:

    python build_webpage.py
"""

import os

HERE      = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(HERE, "panel.html")
OUT_FILE  = os.path.join(HERE, "..", "webpage.h")

HEADER = """/*  webpage.h  -  the web control panel kept in the ESP32 flash
    ------------------------------------------------------------
    DO NOT WRITE IN THIS FILE.
    It is made automatically from  panel/panel.html  by running:

        python panel/build_webpage.py

    Change the page in panel/panel.html (you can open that one in
    your browser to see it), then run the command again.
    ------------------------------------------------------------ */

#ifndef WEBPAGE_H
#define WEBPAGE_H

const char CONTROL_PANEL_PAGE[] PROGMEM = R"HTMLPAGE(
"""

FOOTER = """
)HTMLPAGE";

#endif
"""


def main():
    with open(HTML_FILE, encoding="utf-8") as f:
        html = f.read()

    # The C text ends at  )HTMLPAGE  so the page must never contain it.
    if ")HTMLPAGE" in html:
        raise SystemExit("panel.html must not contain the text )HTMLPAGE")

    with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(HEADER + html + FOOTER)

    print("webpage.h written  ({} bytes of page)".format(len(html)))


main()
