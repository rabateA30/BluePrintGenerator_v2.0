import docx
OUT_PATH = r"Blueprint\Blueprint_CopilotaIA_AgenteCallCenterBackoffice_v1.0.docx"
doc = docx.Document(OUT_PATH)

for i, p in enumerate(doc.paragraphs):
    if "AS-IS Sequence" in p.text:
        print(i, p.text.encode("ascii","replace").decode("ascii"))

print("--- TABLES Step/Attore/Attivita/Sistemi ---")
for ti, t in enumerate(doc.tables):
    hdr = [c.text for c in t.rows[0].cells]
    if hdr == ["Step", "Attore", "Attivit\u00e0", "Sistemi"]:
        print("table", ti, "rows", len(t.rows))
        for ri, row in enumerate(t.rows):
            print(" ", ri, [c.text.encode("ascii","replace").decode("ascii") for c in row.cells])
