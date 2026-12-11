name: blueprint-spanish-instructions
 description: >
   Istruzioni definitive per la generazione di Blueprint in lingua Spagnola (Español).
   Usare quando l'utente richiede output in spagnolo. Definisce template ES, struttura
   documento, regole di accento, checklist lingua e sequenza di generazione obbligatoria.
   Use when: Spanish blueprint, blueprint español, ES blueprint, lingua spagnola.
 disable-model-invocation: false
 user-invocable: true
 ---
 
 # BlueprintGenerator Agent — ISTRUZIONI DEFINITIVE (Español)
 
 > **Attivazione**: queste istruzioni si applicano **ogni volta che l'utente richiede un Blueprint in lingua Spagnola**.
 
 ---
 
 ## Regola Lingua — DOPPIO CHECK OBBLIGATORIO
 
 Tutto il contenuto generato deve essere in **Español correcto** con accenti ortografici precisi.
 
 ### Accenti obbligatori — parole frequenti nel dominio Blueprint
 
 | Errato | Corretto |
 |---|---|
 | proceso | proceso ✓ |
 | analisis | análisis ✓ |
 | informacion | información ✓ |
 | gestion | gestión ✓ |
 | solucion | solución ✓ |
 | comunicacion | comunicación ✓ |
 | validacion | validación ✓ |
 | automatizacion | automatización ✓ |
 | optimizacion | optimización ✓ |
 | configuracion | configuración ✓ |
 | integracion | integración ✓ |
 | clasificacion | clasificación ✓ |
 | implementacion | implementación ✓ |
 | generacion | generación ✓ |
 | documentacion | documentación ✓ |
 | evaluacion | evaluación ✓ |
 | operacion | operación ✓ |
 | visualizacion | visualización ✓ |
 | prediccion | predicción ✓ |
 | actualizacion | actualización ✓ |
 | notificacion | notificación ✓ |
 | planificacion | planificación ✓ |
 | verificacion | verificación ✓ |
 | extraccion | extracción ✓ |
 | revision | revisión ✓ |
 | tecnico | técnico ✓ |
 | metodo | método ✓ |
 | calidad | calidad ✓ |
 | estandar | estándar ✓ |
 | numero | número ✓ |
 | area | área ✓ |
 | critico | crítico ✓ |
 | especifico | específico ✓ |
 | diagnostico | diagnóstico ✓ |
 | automatico | automático ✓ |
 | periodico | periódico ✓ |
 | historico | histórico ✓ |
 
 ### Regole tilde obbligatorie
 
 - **Parole acute** (acento en la última sílaba): terminano in vocale, -n, -s → acento: `también`, `según`, `después`
 - **Parole piane** (acento en la penúltima): terminano in consonante diversa da -n, -s → acento: `fácil`, `útil`
 - **Parole interrogative/esclamative**: sempre accentate → `¿qué?`, `¿cómo?`, `¿cuándo?`, `¿dónde?`, `¿por qué?`
 - **Distinzioni semantiche**: `sí` (sì) vs `si` (se) · `él` (lui) vs `el` (il) · `más` (più) vs `mas` (ma) · `sólo/solo` (verificare contesto)
 
 ### Checklist Lingua prima del salvataggio
 
 ```
 □ Nessuna parola con accento mancante
 □ Tutti i titoli di sezione con accenti corretti
 □ Intestazioni tabelle in español corretto
 □ Testo delle Fichas de Proceso con accenti
 □ Puntos Críticos, KPI e Roadmap con accenti
 □ Nessun termine italiano o inglese mescolato al testo spagnolo
 □ Punteggiatura interrogativa/esclamativa con apertura: ¿ / ¡
 ```
 
 ---
 
 ## Template Standard Obbligatorio
 
 **SEMPRE utilizzare**: `Blueprint_Template_1.5_vacio-ES.docx`
 
 ```
 Template Path: TEMPLATE/Blueprint_Template_1.5_vacio-ES.docx
 ```
 
 ---
 
 <!-- RosaAbate-Mod-111226 -->
 ## Struttura Documento — Template 1.5 ES
 
 ### Titolo principale
 ```
 Blueprint – [NOMBRE PROYECTO]
 ```
 
 ---
 
 ### 1. Resumen Ejecutivo
 Sezione testuale introduttiva a livello documento:
 
 | Campo | Contenuto |
 |---|---|
 | Síntesis del proyecto | Breve sintesi del progetto |
 | Objetivo | Obiettivo complessivo del progetto |
 | Microprocesos identificados | Elenco dei microprocessi coperti |
 
 Adattare i campi nel documento generato. Non ripetere qui contesto operativo,
 vincoli o perimetro dettagliati nella sezione successiva.
 
 ---
 
 ### Per ogni Proceso (ripetibile)
 
 #### 1. Contexto y Finalidad
 
 | Sezione | Contenuto |
 |---|---|
 | **1.1 Alcance** | Contesto operativo nel quale si svolge il processo |
 | **1.2 Finalidad** | Finalità solo quanto necessario a comprendere il contesto, senza ripetere il sommario |
 | **1.3 Perímetro** | EN ALCANCE / FUERA DE ALCANCE |
 | **1.4 Restricciones Clave** | Normativos / Técnicos / Organizativos |
 
 Individuare dalle fonti le macroattività e assegnare a ciascuna un ID stabile e un nome.
 Per ogni macroattività creare esattamente una sequenza AS-IS e una sequenza TO-BE,
 con lo stesso ID e nome; ciascuna sequenza può contenere più passi. Le fichas
 AS-IS e TO-BE usano lo stesso ID. Non accorpare macroattività né moltiplicare le
 sequenze di una stessa macroattività. Il numero di tabelle e righe preesistenti non è
 un limite: duplicare o rimuovere nel solo documento generato le tabelle e le righe
 necessarie, preservando stili e colonne, senza lasciare tabelle residue vuote.
 
 ---
 
 #### Stakeholders y Participantes
 
 **Tabla 0** (10x3) — Roles:
 
 | Rol | Nombre / Unidad Org. | Responsabilidad |
 |---|---|---|
 | … | … | … |
 
 *(9 righe dati — includere Business Owner, Data Owner, IT Owner, Product Owner + specifici progetto)*
 
 ---
 
 #### 2. Proceso AS-IS — Descripción Estructurada
 
 ##### 2.1 Sistemas Involucrados (AS-IS)
 
 **Tabla 1** (8x3):
 
 | Herramienta AS-IS | Descripción / Rol | Tipología |
 |---|---|---|
 | … | … | … |
 
 *(7 righe dati)*
 
 ---
 
 ##### 2.2 AS-IS — Secuencia Operativa
 
 **Tablas 2–4** — modelli iniziali per le sequenze AS-IS:
 
 | Paso | Actividad | Actor | Entrada | Salida | Sistemas |
 |---|---|---|---|---|---|
 | A1 | … | … | … | … | … |
 
 Creare una sola tabella-sequenza per ogni macroattività, intitolata con ID e nome.
 Il numero di sequenze si adatta al processo, non alle tre tabelle iniziali.
 
 ---
 
 ##### 2.3 Fichas de Proceso AS-IS (sezione testuale — OBBLIGATORIA)
 
 Compilare una ficha per ogni macroattività identificata, con lo stesso ID. Formato:
 
 ```
 Ficha [ID]: [NOMBRE MACROACTIVIDAD]
 Entrada: [elementos input específicos]
 Actividades:
   1. [actividad específica]
   2. ...
 Salida: [deliverables]
 Punto Crítico: [limitación específica del proceso actual]
 ```
 
 ---
 
 ##### 2.4 Puntos Críticos Principales (AS-IS)
 
 ```
 Puntos Críticos Generales:
 • [punto crítico específico 1]
 • [punto crítico específico 2]
 • [punto crítico específico N]
 ```
 
 ---
 
 #### 3. Proceso TO-BE
 
 ##### 3.1 Capacidades funcionales con prioridad a la IA
 
 Sostituire titolo e intestazioni della tabella di architettura nel documento generato:
 
 | Macroactividad | Capacidad funcional con prioridad a la IA | Actividad | Resultado esperado | Intervención humana |
 |---|---|---|---|---|
 | … | … | … | … | … |
 
 Collegare ogni capacità proposta alla macroattività corrispondente. Non descrivere
 architettura, componenti tecnici, prodotti, tecnologie, metodi implementativi o
 integrazioni progettate. La soluzione tecnica è demandata al team di delivery.
 
 ---
 
 ##### 3.2 Mapeo funcional de datos TO-BE
 
 **Tabla 6** (3x5):
 
 | Dato | Origen funcional | Destino funcional | Significado funcional | Nota |
 |---|---|---|---|---|
 | … | … | … | … | … |
 
 Conservare la mappatura come descrizione funzionale delle informazioni scambiate.
 Eventuali sistemi esistenti noti possono essere citati come contesto operativo; non
 prescrivere sistemi futuri, formati tecnici o integrazioni progettate.
 
 ---
 
 ##### 3.2b Secuencia Operativa Detallada (TO-BE)
 
 **Tablas 7–9** — modelli iniziali per le sequenze TO-BE:
 
 | Paso | Actividad | Actor | Entrada | Salida | Sistemas | IA + Intervención Humana |
 |---|---|---|---|---|---|---|
 | … | … | … | … | … | … | … |
 
 Creare una sola sequenza TO-BE per ogni macroattività AS-IS, con lo stesso ID e nome.
 Compilare sempre la colonna IA + intervención humana, distinguendo il contributo
 proposto dell'IA dalle responsabilità umane. Nella colonna Sistemas citare soltanto
 eventuali sistemi esistenti noti come contesto operativo, non sistemi futuri prescritti.
 Non inserire scelte tecniche o architetturali in nessuna parte del TO-BE.
 
 ---
 
 ##### 3.3 Fichas de Proceso TO-BE (sezione testuale — OBBLIGATORIA)
 
 Compilare una ficha per ogni macroattività AS-IS con lo stesso ID. Formato:
 
 ```
 Ficha [ID]: [NOMBRE MACROACTIVIDAD]
 Entrada:
   • [input específico]
 Actividades:
   1. [actividad optimizada con IA]
   2. ...
 Salida:
   • [deliverable mejorado]
 ```
 
 ---
 
 ##### 3.4 Que NO hace la IA (OBBLIGATORIA)
 
 ```
 • [limitación IA 1 — decisiones que requieren criterio humano]
 • [limitación IA 2]
 • [limitación IA N]
 ```
 
 ---
 
 #### 4. Delta AS-IS vs TO-BE
 
 ##### 4.1 Impactos Operativos
 
 ```
 • [impacto operativo específico 1]
 • [impacto operativo específico 2]
 • [impacto operativo específico N]
 ```
 
 ##### 4.2 Invariantes (No Cambia)
 
 ```
 • [elemento invariante 1]
 • [elemento invariante 2]
 • [elemento invariante N]
 ```
 
 ---
 
 #### 5. Hoja de Ruta (Draft)
 
 Proposta sintetica e indicativa, distinta dal piano effettivo che definirà la factory.
 Non imporre fasi, calendario o durata; eventuali durate devono essere supportate e
 qualificate come stime, mai inventate. Se non disponibili, indicare «No estimada»
 anziché inventare valori o lasciare il testo segnaposto del template.
 
 **Tabla 10** (3x4):
 
 | Fase | Objetivo | Entregable | Duración Estimada |
 |---|---|---|---|
 | … | … | … | … |
 
 Adattare il numero di righe alle fasi proposte.
 
 ---
 
 #### 6. KPI
 
 **KPI Cuantitativos**
 
 **Tabla 11** (7x4):
 
 | KPI | AS-IS (Situación Actual) | Objetivo TO-BE | Método de Medición |
 |---|---|---|---|
 | … | … | … | … |
 
 *(6 righe dati — inserire valori numerici baseline + target)*
 
 **KPI Cualitativos**
 
 **Tabla 12** (5x3):
 
 | KPI | Objetivo TO-BE | Método de Medición |
 |---|---|---|
 | … | … | … |
 
 *(4 righe dati)*
 
 ---
 
 ## Riepilogo Tabelle — Template 1.5 ES
 
 Numeri e dimensioni si riferiscono al template originale; le sequenze sono dinamiche.
 
 | # | Nombre | Dim. | Columnas |
 |---|---|---|---|
 | Tabla 0 | Roles | 10x3 | Rol \| Nombre/Unidad Org. \| Responsabilidad |
 | Tabla 1 | Sistemas AS-IS | 8x3 | Herramienta AS-IS \| Descripción/Rol \| Tipología |
 | Tabla 2 | AS-IS Secuencia A | 6x6 | Paso \| Actividad \| Actor \| Entrada \| Salida \| Sistemas |
 | Tabla 3 | AS-IS Secuencia B | 5x6 | Paso \| Actividad \| Actor \| Entrada \| Salida \| Sistemas |
 | Tabla 4 | AS-IS Secuencia C | 5x6 | Paso \| Actividad \| Actor \| Entrada \| Salida \| Sistemas |
 | Tabla 5 | Capacidades funcionales con prioridad a la IA | adattata | Macroactividad \| Capacidad funcional \| Actividad \| Resultado \| Intervención humana |
 | Tabla 6 | Mapeo funcional de datos TO-BE | adattata | Dato \| Origen funcional \| Destino funcional \| Significado funcional \| Nota |
 | Tabla 7 | TO-BE Secuencia A | 7x7 | Paso \| Actividad \| Actor \| Entrada \| Salida \| Sistemas \| IA+HITL |
 | Tabla 8 | TO-BE Secuencia B | 4x7 | idem |
 | Tabla 9 | TO-BE Secuencia C | 4x7 | idem |
 | Tabla 10 | Hoja de Ruta | 3x4 | Fase \| Objetivo \| Entregable \| Duración Estimada |
 | Tabla 11 | KPI Cuantitativos | 7x4 | KPI \| AS-IS \| Objetivo TO-BE \| Método de Medición |
 | Tabla 12 | KPI Cualitativos | 5x3 | KPI \| Objetivo TO-BE \| Método de Medición |
 
 ---
 
 ## Helper Functions Python — OBBLIGATORIE
 
 ```python
 def find_para(doc, text_fragment, style=None, start=0):
     """Usare sempre invece di indici fissi."""
     if start < 0:
         raise ValueError("start must be >= 0")
     for para in doc.paragraphs[start:]:
         if text_fragment not in para.text:
             continue
         if style is not None:
             para_style = getattr(getattr(para, "style", None), "name", None)
             if para_style != style:
                 continue
         return para
     raise ValueError(
         f"Paragraph not found: fragment={text_fragment!r}, style={style!r}, start={start}"
     )
 
 def set_para_text(para, new_text):
     """Sostituisce testo preservando il formatting."""
     try:
         if para.runs:
             first_run = para.runs[0]
             font_name  = first_run.font.name
             font_size  = first_run.font.size
             font_bold  = first_run.font.bold
             font_italic = first_run.font.italic
             para.clear()
             new_run = para.add_run(new_text)
             if font_name:   new_run.font.name   = font_name
             if font_size:   new_run.font.size   = font_size
             if font_bold:   new_run.font.bold   = font_bold
             if font_italic: new_run.font.italic = font_italic
         else:
             para.text = new_text
     except Exception:
         para.text = new_text
 ```
 
 ---
 
 ## Sequenza di Generazione — OBBLIGATORIA
 
 ```python
 def generate_spanish_blueprint_1_5():
     # 1. Caricare template 1.5 ES
     template_path = r"...\Blueprint_Template_1.5_vacio-ES.docx"
 
     # 2. Compilare Resumen Ejecutivo: sintesi, obiettivo, microprocessi
     # 3. Compilare Contexto y Finalidad: contesto, vincoli e perimetro senza ripetizioni
     # 4. Compilar Tabla 0 (Roles) — min 4 righe
     # 5. Compilar Tabla 1 (Sistemas AS-IS) — min 3 righe
     # 6. Identificare macroattività e creare una sequenza AS-IS per ciascuna
     # 7. Compilar Fichas AS-IS (2.3) — una per macroattività, con lo stesso ID
     # 8. Compilar Puntos Críticos (2.4)
     # 9. Sostituire architettura con capacità funzionali IA-first, senza scelte tecniche
     # 10. Compilar Mapeo Datos TO-BE in termini funzionali
     # 11. Creare una sequenza TO-BE per macroattività, con ID AS-IS e colonna IA+HITL
     # 12. Compilar Fichas TO-BE (3.3) — una per macroattività, con lo stesso ID
     # 13. Compilar sección 3.4 "Que NO hace la IA"
     # 14. Compilar Delta 4.1 Impactos + 4.2 Invariantes
     # 15. Compilar Hoja de Ruta come proposta sintetica e indicativa
     # 16. Compilar Tabla 11 (KPI Cuantitativos) — valori numerici precisi
     # 17. Compilar Tabla 12 (KPI Cualitativos)
     # 18. Salvare come Blueprint_[NombreProyecto]_ES_FINAL.docx
 ```
 
 ---
 
 ## Validation Checklist
 
 ```
 □ Template Blueprint_Template_1.5_vacio-ES.docx utilizzato
 □ Resumen Ejecutivo: sintesi progetto, obiettivo e microprocessi
 □ Contexto y Finalidad: contesto, vincoli e perimetro, senza ripetere il sommario
 □ Tabla 0 — Roles (min 4 righe)
 □ Tabla 1 — Herramientas AS-IS (min 3 righe)
 □ Una sequenza e una ficha AS-IS per ogni macroattività, con ID coerente
 □ Puntos Críticos 2.4 — specifici del dominio
 □ Capacità funzionali IA-first, senza architettura o scelte tecniche
 □ Mapeo Datos TO-BE funzionale, senza integrazioni progettate
 □ Una sequenza e una ficha TO-BE per ogni macroattività AS-IS, con stesso ID
 □ Colonna "IA + Intervención Humana" compilata
 □ Sección 3.4 "Que NO hace la IA" presente
 □ Delta 4.1 Impactos Operativos
 □ Delta 4.2 Invariantes (No Cambia)
 □ Hoja de Ruta sintetica e indicativa, non piano della factory
 □ Tabla 11 — KPI Cuantitativos con baseline + objetivo TO-BE numerici
 □ Tabla 12 — KPI Cualitativos con método de medición
 □ Output: Blueprint_[NombreProyecto]_ES_FINAL.docx
 ```