# Cache-Memory-Simulator-Python
Acest proiect este un simulator software interactiv dezvoltat în **Python**, conceput pentru a demistifica funcționarea internă a memoriei cache. Aplicația vizualizează în timp real modul în care datele sunt transferate, stocate și evacuate folosind arhitectura **Direct Mapped** (Mapare Directă).

## ✨ Caracteristici Principale
**Simulare Fidelă:** Implementează algoritmi de descompunere a adresei fizice în câmpurile **Tag**, **Index** și **Offset** prin operații pe biți.
**Interfață Grafică Modernă:** Dezvoltată folosind biblioteca **CustomTkinter**, oferind suport pentru Dark Mode și o experiență de utilizare fluidă.
**Vizualizare Granulară:** Fiecare linie de cache este reprezentată grafic, incluzând biții de validitate (**VAL/INV**), eticheta (**TAG**) și datele efective.
**Analiză Statistică:** Calcularea automată a ratei de succes (**Hit Rate**) și a ratei de eșec (**Miss Rate**).

## 🛠️ Arhitectura Sistemului
Proiectul este structurat modular pentru a asigura o separare clară a responsabilităților (Separation of Concerns):
**`main.py`**: Orchestratorul care instanțiază componentele hardware (RAM 256B, Cache 8 linii) și pornește simularea.
**`cache.py`**: „Creierul” aplicației, care gestionează logica de decizie Hit/Miss și decodificarea adreselor.
**`memory.py`**: Simulează memoria principală (RAM) ca un vector liniar și gestionează alinierea blocurilor de date.
**`block.py`**: Definește unitatea fundamentală de stocare (**Cache Line**), încapsulând bitul de validitate și tag-ul.
**`gui.py`**: Gestionează interfața grafică și feedback-ul vizual prin evenimente.

## ⌨️ Controale și Utilizare
Utilizatorul poate interacționa cu simulatorul prin următoarele elemente:

| Element | Funcție |
| :--- | :--- |
| **Input Adresă** | Introducerea manuală a adresei de memorie (număr întreg). |
| **Buton Accesează** | Declanșează logica de căutare în cache și actualizarea UI-ului. |
| **Reset Cache** | Invalidează toate datele și resetează statisticile (**Master Clear**). |
| **Feedback Vizual** | Liniile pulsează în **Verde** (#14522d) pentru un **HIT** și **Roșu** (#631c1c) pentru un **MISS**. |



## 🚀 Scenarii de Validare
Simulatorul permite testarea conceptelor teoretice fundamentale:
1. **Cold Miss:** Popularea inițială a cache-ului când este gol (biții Valid = 0).
2. **Spatial Locality Hit:** Succes la accesarea adreselor vecine aduse în același bloc (ex: adresa 11 după adresa 10).
3. **Conflict Miss (Eviction):** Suprascrierea datelor vechi când două adrese diferite mapează pe același index.
