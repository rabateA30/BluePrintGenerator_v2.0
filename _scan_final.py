import docx, re
OUT_PATH = r"Blueprint\Blueprint_CopilotaIA_AgenteCallCenterBackoffice_v1.0.docx"
doc = docx.Document(OUT_PATH)

def check_runs(runs, ctx):
    for r in runs:
        if re.fullmatch(r"X+", r.text or ""):
            print(ctx, "-> leftover:", repr(r.text))

for i, p in enumerate(doc.paragraphs):
    check_runs(p.runs, f"para[{i}]")
for ti, t in enumerate(doc.tables):
    for ri, row in enumerate(t.rows):
        for ci, cell in enumerate(row.cells):
            for p in cell.paragraphs:
                check_runs(p.runs, f"table[{ti}] row[{ri}] col[{ci}]")
print("SCAN DONE")
