# Blueprint Generator Agent - Template 1.5 METODOLOGIA COMPLETA
 
 > **Nota di versione**: questo file mantiene il nome storico `TEMPLATE_1.4_UPDATE.md`, ma il suo contenuto sostituisce le precedenti istruzioni 1.4 e definisce il template standard **1.5** da usare come riferimento.
 
 <!-- RosaAbate-Mod-111226 -->
 ## Nuovo Template Standard
 **IMPORTANTE**: Usare `Blueprint_Template_1.5_vuoto.docx` per italiano/inglese e
 `Blueprint_Template_1.5_vacio-ES.docx` per spagnolo. Questo documento sostituisce le
 indicazioni precedenti relative al template 1.4; per lo spagnolo applicare anche la
 skill `.github/skills/ISTRUZIONI_DEFINITIVE_BLUEPRINT-ES.md`.
 
 ### Posizione Template
 ```
 Italiano/inglese: TEMPLATE/Blueprint_Template_1.5_vuoto.docx
 Spagnolo: TEMPLATE/Blueprint_Template_1.5_vacio-ES.docx
 ```
 
 ---
 
 ## Struttura Documento Template 1.5 — COMPLETA
 
 ### Livello Documento
 
 ```
 Blueprint – [NOME PROGETTO]
 ```
 
 ---
 
 ### 1. Sommario Esecutivo
 Sezione introduttiva a livello documento (prima di qualsiasi processo):
 
 | Campo | Contenuto |
 |---|---|
 | Sintesi del progetto | Breve descrizione del progetto |
 | Obiettivo | Obiettivo complessivo del progetto |
 | Microprocessi identificati | Elenco dei microprocessi coperti |
 
 Adattare i campi del documento generato a questi contenuti senza ripetere l'analisi di
 contesto, vincoli e perimetro della sezione successiva.
 
 ---
 
 ### Processo N: [NOME PROCESSO]
 Ogni processo segue la struttura seguente (ripetibile per più processi).
 
 ---
 
 #### Contesto e Finalità
 
 | Campo | Contenuto |
 |---|---|
 | **Contesto e finalità** | Contesto operativo del processo e finalità solo quanto necessario a comprenderlo, senza ripetere il sommario |
 | **Vincoli chiave** | Vincoli normativi, tecnici, organizzativi |
 | **Perimetro IN SCOPE** | Attività/sistemi inclusi |
 | **Perimetro OUT OF SCOPE** | Attività/sistemi esclusi |
 
 ---
 
 #### Stakeholder & Partecipanti
 
 **Table 0** — Ruoli (12x3):
 
 | Ruolo | Nome / Unità Org. | Responsabilità |
 |---|---|---|
 | … | … | … |
 
 *(12 righe dati disponibili)*
 
 ---
 
 #### Processo AS-IS – Descrizione Strutturata
 
 ##### Sistemi Coinvolti (AS-IS)
 
 **Table 1** — Sistemi (10x3):
 
 | Sistema | Ruolo | Tipologia |
 |---|---|---|
 | … | … | … |
 
 *(10 righe dati disponibili)*
 
 ---
 
 ##### AS-IS Process Cards
 
 **Table 2** — AS-IS Process Cards (5x6):
 
 | Macroattività | Input | Attività | Output | Punto Critico | Intervento Umano |
 |---|---|---|---|---|---|
 | … | … | … | … | … | … |
 
 Individuare le macroattività dalle fonti, assegnando a ciascuna un identificatore stabile.
 Adattare il numero di righe alle macroattività effettive; non inventarne per riempire il template.
 
 ---
 
 ##### AS-IS Sequenze Operative
 
 **AS-IS — [ID E NOME MACROATTIVITÀ]**
 
 **Table 3** — AS-IS Sequenza A (9x4):
 
 | Step | Attore | Attività | Sistemi |
 |---|---|---|---|
 | … | … | … | … |
 
 Creare esattamente una sequenza per ciascuna macroattività identificata nelle process
 card, con lo stesso ID e nome e tutti i passi pertinenti. Adattare dinamicamente numero
 di tabelle e righe nel documento generato: le due tabelle iniziali non sono né un limite
 né due parti obbligatorie. Duplicare o rimuovere tabelle secondo necessità, preservando
 stili e colonne; non lasciare tabelle residue vuote.
 
 ---
 
 ##### 2.4 Pain Point Principali (AS-IS)
 
 ```
 Pain Point Generali:
 • [pain point specifico 1]
 • [pain point specifico 2]
 • [pain point specifico N]
 ```
 
 ---
 
 #### Processo TO-BE
 
 ##### 3.1 Capacità funzionali AI-first
 
 Sostituire titolo e intestazioni della tabella di architettura nel documento generato:
 
 | Macroattività | Capacità funzionale AI-first | Risultato atteso |
 |---|---|---|
 | … | … | … |
 
 Descrivere le capacità proposte per le macroattività, senza architettura, componenti
 tecnici, tecnologie, prodotti, metodi implementativi o integrazioni progettate.
 La scelta della soluzione tecnica spetta al team di delivery. Le capacità sono proposte
 funzionali, non impegni di implementazione.
 
 ---
 
 ##### 3.2 Sequenza Operativa di Dettaglio
 
 **TO-BE — [ID E NOME MACROATTIVITÀ]**
 
 **Table 6** — TO-BE Sequenza A (7x5):
 
 | Step | Attore | Attività | AI + Intervento Umano | Sistemi |
 |---|---|---|---|---|
 | … | … | … | … | … |
 
 Creare esattamente una sequenza TO-BE per ogni macroattività, con lo stesso ID della
 sequenza AS-IS corrispondente; adattare dinamicamente tabelle e righe come per l'AS-IS.
 Descrivere la proposta AI-first per passi funzionali e compilare sempre la colonna
 AI + intervento umano. Nella colonna Sistemi citare solo eventuali sistemi esistenti
 noti come contesto operativo, senza prescrivere sistemi futuri; non introdurre scelte
 tecniche o architetturali in nessuna parte del TO-BE.
 
 ---
 
 #### Delta AS-IS vs TO-BE
 
 ```
 Situazione Attuale (AS-IS) — Limitazioni:
 • [limitazione specifica 1]
 • [limitazione specifica 2]
 
 Impatti Operativi TO-BE:
 • [miglioramento operativo 1]
 • [miglioramento operativo 2]
 
 Invarianti (non cambia):
 • [elemento invariante 1]
 • [elemento invariante 2]
 
 Nuovi Requisiti Abilitanti:
 • [requisito abilitante 1]
 • [requisito abilitante 2]
 
 Situazione Obiettivo (TO-BE) — Benefici:
 • [beneficio specifico 1]
 • [beneficio specifico 2]
 ```
 
 ---
 
 #### 5. Roadmap Draft
 
 La roadmap è una proposta sintetica e indicativa; il piano effettivo sarà definito dalla
 factory. Non imporre numero di fasi o calendario. Indicare eventuali durate solo se
 supportate e qualificate come stime, senza inventarle.
 
 **Table 9** — Roadmap (7x4):
 
 | Fase | Step | Task | Deliverable |
 |---|---|---|---|
 | … | … | … | … |
 
 Adattare il numero di righe alle fasi proposte.
 
 ---
 
 #### 6. KPI
 
 **KPI Quantitativi**
 
 **Table 10** — KPI Quantitativi (5x4):
 
 | KPI | Baseline AS-IS | Target TO-BE | % Miglioramento |
 |---|---|---|---|
 | … | … | … | … |
 
 *(4 righe dati disponibili — inserire valori numerici specifici)*
 
 **KPI Qualitativi**
 
 **Table 11** — KPI Qualitativi (5x3):
 
 | KPI | Target | Metodo di Misurazione |
 |---|---|---|
 | … | … | … |
 
 *(4 righe dati disponibili)*
 
 ---
 
 ## Riepilogo Tabelle — Template 1.5 italiano/inglese
 
 I numeri si riferiscono alle tabelle originali, prima degli adattamenti dinamici:
 
 | # | Nome | Dimensioni | Colonne |
 |---|---|---|---|
 | Table 0 | Ruoli | 12x3 | Ruolo \| Nome/Unità Org. \| Responsabilità |
 | Table 1 | Sistemi Coinvolti AS-IS | 10x3 | Sistema \| Ruolo \| Tipologia |
 | Table 2 | AS-IS Process Cards | 5x6 | Macroattività \| Input \| Attività \| Output \| Punto Critico \| Intervento Umano |
 | Table 3–4 | Sequenze AS-IS iniziali | variabili | Una sequenza per macroattività; adattare il numero |
 | Table 5 | Capacità funzionali AI-first | adattata | Macroattività \| Capacità funzionale \| Risultato atteso |
 | Table 6–8 | Sequenze TO-BE iniziali | variabili | Una sequenza per macroattività; adattare il numero |
 | Table 9 | Roadmap | 7x4 | Fase \| Step \| Task \| Deliverable |
 | Table 10 | KPI Quantitativi | 5x4 | KPI \| Baseline AS-IS \| Target TO-BE \| % Miglioramento |
 | Table 11 | KPI Qualitativi | 5x3 | KPI \| Target \| Metodo di Misurazione |
 
 ---
 
 ## Differenze rispetto al Template 1.4
 
 | Elemento | Template 1.4 | Template 1.5 |
 |---|---|---|
 | File template | `Blueprint_1.4_vuoto.docx` | `Blueprint_Template_1.5_vuoto.docx` |
 | Sommario Esecutivo | Assente | **Presente** (sezione 1) |
 | Ruoli | 8 righe | **12 righe** |
 | Sistemi coinvolti | 7 righe | **10 righe** |
 | AS-IS Process Cards | Pain Point (col 5) | **Punto Critico** + **Intervento Umano** |
 | AS-IS Sequenze | 6 colonne (con Output) | **4 colonne**: Step\|Attore\|Attività\|Sistemi |
 | Data Mapping | Tabella dedicata (7x5) | **Rimossa** |
 | Architettura Funzionale | 8x4 (con colonna Note) | **8x3** (senza Note) |
 | TO-BE Sequenze | 7 colonne | **5 colonne**: Step\|Attore\|Attività\|AI+HITL\|Sistemi |
 | Roadmap | Fase\|Obiettivo\|Output\|Durata | **Fase\|Step\|Task\|Deliverable** |
 | Totale tabelle | 13 | **12** |
 
 ---
 
 ## Sequenza di Generazione — OBBLIGATORIA
 
 1. **Template**: usare il template 1.5 della lingua scelta
 2. **Sommario Esecutivo**: sintesi progetto, obiettivo e microprocessi
 3. **Contesto e Finalità**: contesto operativo, vincoli, perimetro IN/OUT, senza ripetizioni
 4. **AS-IS**: identificare le macroattività e creare una sequenza per ciascuna, adattando tabelle e righe
 5. **Pain Point**: Specifici del dominio, non generici
 6. **Capacità funzionali AI-first**: sostituire la tabella di architettura senza scelte tecniche
 7. **TO-BE**: una sequenza per macroattività AS-IS, con `AI + Intervento Umano`
 8. **Delta AS-IS vs TO-BE**: Tutte e 5 le sottosezioni
 9. **Roadmap**: proposta sintetica e indicativa, non piano della factory
 10. **KPI**: Quantitativi con numeri specifici, qualitativi con metodo misura
 11. **Output**: Salvare come `Blueprint_{nome_progetto}_COMPLETO.docx`
 
 ---
 
 ## Validation Checklist
 
 ```
 □ File template 1.5 utilizzato come base
 □ Sommario: sintesi progetto, obiettivo e microprocessi
 □ Contesto operativo, vincoli e perimetro IN/OUT distinti dal sommario
 □ Table 0 — Ruoli (min. 4 righe compilate)
 □ Table 1 — Sistemi coinvolti AS-IS (min. 3 righe)
 □ Process Cards AS-IS: una voce per macroattività identificata
 □ Una sequenza AS-IS per macroattività, con ID coerente
 □ Pain Point principali (min. 3 specifici del dominio)
 □ Capacità funzionali AI-first senza tecnologie o architettura; scelte tecniche al delivery
 □ Una sequenza TO-BE per macroattività AS-IS, con stesso ID e colonna AI+Intervento Umano
 □ Delta AS-IS vs TO-BE (tutte 5 sottosezioni)
 □ Roadmap sintetica e indicativa, distinta dal piano della factory
 □ KPI Quantitativi con valori numerici e % miglioramento
 □ KPI Qualitativi con metodo di misurazione
 ```