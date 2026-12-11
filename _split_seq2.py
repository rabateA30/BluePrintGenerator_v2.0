# -*- coding: utf-8 -*-
"""Divide la AS-IS Sequence (parte 2) in due sequenze distinte:
 - parte 2: Gestione e-mail Backoffice (solo, senza consultazione SF/risoluzione)
 - parte 3 (nuova): Assistenza Contact Management + consultazione informazioni cliente in SF
 - parte 3 esistente (Comunicazione manuale della risoluzione) diventa parte 4
Script temporaneo, da eliminare dopo l'uso."""
import copy
import docx
from docx.text.paragraph import Paragraph
from docx.table import Table
from docx.oxml.ns import qn

OUT_PATH = r"Blueprint\Blueprint_CopilotaIA_AgenteCallCenterBackoffice_v1.0.docx"
doc = docx.Document(OUT_PATH)


def fill_cell(cell, text):
    para = cell.paragraphs[0]
    if para.runs:
        para.runs[0].text = text
        for extra in para.runs[1:]:
            extra.text = ""
    else:
        para.add_run(text)


# 1. Trova i paragrafi etichetta
label_p2 = None
label_p3_resolution = None
for p in doc.paragraphs:
    if p.text.startswith("AS-IS Sequence (parte 2)"):
        label_p2 = p
    if p.text.startswith("AS-IS Sequence (parte 3)"):
        label_p3_resolution = p
assert label_p2 is not None and label_p3_resolution is not None

# 2. Tabella email (subito dopo label_p2)
table_email_elm = label_p2._p.getnext()
assert table_email_elm.tag == qn("w:tbl")
table_email = Table(table_email_elm, label_p2._parent)

# 3. Rimuove le ultime 3 righe dati (SF consultation + 2 righe comunicazione risoluzione)
for _ in range(3):
    last_row = table_email.rows[-1]
    last_row._tr.getparent().remove(last_row._tr)

# 4. Aggiorna etichetta parte 2 (solo e-mail)
runs = label_p2.runs
runs[0].text = "AS-IS Sequence (parte 2) \u2013 "
runs[1].text = "Gestione e-mail Backoffice (Rif. SPA_26_163 \u2013 6.1.2)"
for r in runs[2:]:
    r.text = ""

# 5. Nuova etichetta "parte 3" (Contact Management + consultazione SF), duplicando label_p2
new_label_elm = copy.deepcopy(label_p2._p)
table_email_elm.addnext(new_label_elm)
new_label_p = Paragraph(new_label_elm, label_p2._parent)
nruns = new_label_p.runs
nruns[0].text = (
    "AS-IS Sequence (parte 3) \u2013 Assistenza manuale all'agente di back-office: gestione "
    "della chiamata in Contact Management e consultazione di informazioni cliente in SF "
    "(Rif. SPA_25_4 \u2013 6.1.12; SPA_26_163 \u2013 6.1.6)"
)
for r in nruns[1:]:
    r.text = ""

# 6. Nuova tabella (duplica la struttura della tabella "parte 1", 9 righe = header + 8 dati)
table_p1_elm = None
for p in doc.paragraphs:
    if p.text.startswith("AS-IS Sequence (parte 1)"):
        table_p1_elm = p._p.getnext()
        break
assert table_p1_elm is not None and table_p1_elm.tag == qn("w:tbl")

new_tbl_elm = copy.deepcopy(table_p1_elm)
new_label_elm.addnext(new_tbl_elm)
new_table = Table(new_tbl_elm, label_p2._parent)

steps_cm_sf = [
    ["1", "Agente", "Avvia o riceve la chiamata in Contact Management (CM ACD)", "CM ACD"],
    ["2", "Agente", "Ascolta il cliente e individua da solo le informazioni rilevanti (DNI, indirizzo, email), senza alcuna evidenziazione automatica", "CM ACD"],
    ["3", "Agente", "Decide autonomamente le risposte o le azioni da proporre al cliente, basandosi solo sulla propria esperienza", "\u2013"],
    ["4", "Agente", "Prende manualmente appunti durante la chiamata, senza un riepilogo strutturato e progressivo", "CM ACD"],
    ["5", "Agente", "Al termine della chiamata, compila a mano il riepilogo finale e crea manualmente la Solicitud CM ACD inserendo tutti i campi raccolti", "CM ACD"],
    ["6", "Utente Interno", "Quando necessita di analizzare un caso o un cliente (reclamaciones, suministros, chiamate), naviga manualmente pi\u00f9 schermate SF", "Salesforce"],
    ["7", "Utente Interno", "Ricostruisce da solo storico e stato del cliente, senza un agente conversazionale in linguaggio naturale", "Salesforce"],
    ["8", "Utente Interno", "L'accesso alle informazioni \u00e8 regolato solo dai permessi standard SF, senza un controllo di ruolo dedicato a un agente IA", "Salesforce"],
]
for i, row_vals in enumerate(steps_cm_sf):
    row = new_table.rows[i + 1]
    for c, val in zip(row.cells, row_vals):
        fill_cell(c, val)

# 7. Rinomina l'etichetta esistente "parte 3" (Comunicazione risoluzione) -> "parte 4"
rruns = label_p3_resolution.runs
rruns[0].text = (
    "AS-IS Sequence (parte 4) \u2013 Comunicazione manuale della risoluzione "
    "(Rif. SM100 SPA_26_379 \u2013 6.1.12)"
)
for r in rruns[1:]:
    r.text = ""

doc.save(OUT_PATH)
print("SPLIT SEQUENZE OK")
