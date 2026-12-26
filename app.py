A continuación tienes el código **completo, listo para ejecutar**. He mantenido toda la lógica y el contenido apologético original, pero lo he envuelto en una **estética de la Orden del Temple**: cruz roja, pergamino, piedra, oro, tipografía gótica/medieval, barras de vida, terrazas del Purgatorio y retroalimentación visual épica.

```python
"""
PURGATORIUM — Para Apologetas
Versión Templaria Profesional e Interactiva

Estética: Orden del Temple · Cruz Roja · Pergamino · Piedra y Oro

Cómo ejecutar:
    streamlit run app.py

Requisitos:
    pip install streamlit
"""

import random
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

import streamlit as st

# ============================================================
# 0. ESTÉTICA TEMPLARIA (CSS)
# ============================================================
TEMPLAR_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700;900&family=Cinzel+Decorative:wght@700&family=MedievalSharp&display=swap');

:root {
  --gold: #d4af37;
  --gold-dim: #b8860b;
  --red: #8b1a1a;
  --red-dark: #5a0f0f;
  --dark: #0b0b0b;
  --stone: #1f1f1f;
  --parchment: #f0e6d2;
  --parchment-dark: #e6d8bd;
  --text-dark: #3a2e22;
  --border: #4a4a4a;
}

.stApp {
  background: var(--dark);
  color: var(--parchment);
  font-family: 'Cinzel', serif;
}

/* Títulos */
h1, h2, h3, h4, .templar-title {
  font-family: 'Cinzel Decorative', 'Cinzel', serif !important;
  color: var(--gold) !important;
  text-transform: uppercase;
  letter-spacing: 3px;
  text-shadow: 0 0 12px rgba(212, 175, 55, 0.35);
}

/* Tarjeta pergamino */
.templar-card {
  background: var(--parchment);
  color: var(--text-dark);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 1.5rem 2rem;
  margin: 1rem 0;
  box-shadow: 0 6px 18px rgba(0,0,0,0.55);
}

/* Tarjeta objeción */
.objection-card {
  background: linear-gradient(135deg, var(--parchment) 0%, var(--parchment-dark) 100%);
  border-left: 6px solid var(--red);
  padding: 1.5rem;
  margin: 1rem 0;
  color: var(--text-dark);
  font-style: italic;
  position: relative;
  border-radius: 0 10px 10px 0;
}
.objection-card::before {
  content: '♰';
  position: absolute;
  top: -12px;
  right: -12px;
  font-size: 3.5rem;
  color: rgba(139,26,26,0.12);
  transform: rotate(-12deg);
  pointer-events: none;
}

/* Botones templarios */
.stButton > button {
  background: linear-gradient(180deg, #3a3a3a 0%, #1a1a1a 100%) !important;
  border: 2px solid var(--gold) !important;
  color: var(--gold) !important;
  font-family: 'Cinzel', serif !important;
  font-weight: 700 !important;
  text-transform: uppercase !important;
  letter-spacing: 1px !important;
  transition: all 0.25s !important;
  box-shadow: 0 4px 0 var(--red-dark) !important;
  border-radius: 6px !important;
}
.stButton > button:hover {
  background: var(--red) !important;
  color: #fff !important;
  border-color: var(--gold) !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 7px 0 var(--red-dark) !important;
}
.stButton > button:active {
  transform: translateY(1px) !important;
  box-shadow: 0 0 0 var(--red-dark) !important;
}

/* Botón primario (cruzada) */
.btn-cruzada {
  background: var(--red) !important;
  color: #fff !important;
  border-color: var(--gold) !important;
}

/* Vidas */
.heart-full { color: #e63946; font-size: 1.6rem; }
.heart-empty { color: #444; font-size: 1.6rem; }

/* Barra de progreso de terrazas */
.terraza-bar {
  background: #111;
  border: 2px solid var(--gold);
  height: 24px;
  border-radius: 12px;
  overflow: hidden;
  margin: 1rem 0;
}
.terraza-fill {
  background: linear-gradient(90deg, var(--gold), var(--red));
  height: 100%;
  width: 0%;
  transition: width 0.6s ease;
}

/* Resultados */
.rango-box {
  border: 2px solid var(--gold);
  padding: 1rem;
  border-radius: 10px;
  margin: 1rem 0;
  text-align: center;
  background: rgba(212, 175, 55, 0.06);
}

/* Flash feedback */
.flash-ok {
  color: #2ecc71;
  font-weight: 900;
  text-shadow: 0 0 12px #2ecc71;
  animation: pulseGreen 0.8s infinite;
}
.flash-bad {
  color: #e74c3c;
  font-weight: 900;
  text-shadow: 0 0 12px #e74c3c;
  animation: pulseRed 0.8s infinite;
}

@keyframes pulseGreen {
  0%,100% { opacity: 1; }
  50% { opacity: 0.55; }
}
@keyframes pulseRed {
  0%,100% { opacity: 1; }
  50% { opacity: 0.55; }
}

/* Ocultar elementos por defecto de Streamlit que rompan la inmersión */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

</style>
"""

st.markdown(TEMPLAR_CSS, unsafe_allow_html=True)

# ============================================================
# 1. DATOS DEL JUEGO
# ============================================================

@dataclass(frozen=True)
class Pregunta:
    tema: str
    pregunta: str
    opciones: List[str]
    correcta: int
    explicacion: str


# ---------- Preguntas contra Protestantes ----------
PREGUNTAS_PROTESTANTES: List[Pregunta] = [
    Pregunta(
        tema="Sola Scriptura",
        pregunta="La Biblia es la única autoridad. La Tradición y el Magisterio son invenciones humanas posteriores.",
        opciones=[
            "Correcto. Solo la Escritura es inspirada e infalible.",
            "La Escritura es norma suprema, pero la Tradición apostólica y el Magisterio la interpretan legítimamente (2 Tes 2,15; 1 Tim 3,15).",
            "La Tradición es igual de importante que la Biblia y puede contradecirla.",
            "El Papa puede cambiar lo que dice la Biblia cuando quiera.",
        ],
        correcta=1,
        explicacion="San Pablo manda mantener las tradiciones orales y escritas (2 Tes 2,15). La Iglesia es 'columna y fundamento de la verdad' (1 Tim 3,15). La Escritura nació dentro de la Iglesia, no al margen de ella.",
    ),
    Pregunta(
        tema="Iglesia visible",
        pregunta="Jesús no fundó una institución jerárquica. La verdadera Iglesia es invisible y solo de los creyentes.",
        opciones=[
            "Exacto. Cualquier grupo de creyentes es la Iglesia.",
            "Jesús fundó una Iglesia visible con autoridad (Mt 16,18-19; 18,17-18) y sucesión apostólica.",
            "La Iglesia solo existe en el cielo.",
            "Pedro nunca tuvo autoridad especial sobre los demás apóstoles.",
        ],
        correcta=1,
        explicacion="Mt 16,18-19 entrega a Pedro las llaves y el poder de atar y desatar. Mt 18,17 habla de 'decirlo a la Iglesia'. Hechos y las cartas pastorales muestran estructura (obispos, presbíteros, diáconos).",
    ),
    Pregunta(
        tema="María",
        pregunta="Llamar a María 'Madre de Dios' es exagerado e idolátrico. Ella solo fue madre de la naturaleza humana de Jesús.",
        opciones=[
            "Correcto. Solo se puede decir 'Madre de Jesús', no de Dios.",
            "Como Jesús es una sola Persona divina, María es verdaderamente Madre de Dios (Theotokos). Negarlo divide a Cristo.",
            "María es divina como Dios.",
            "El título Theotokos fue inventado en la Edad Media.",
        ],
        correcta=1,
        explicacion="El Concilio de Éfeso (431) definió Theotokos precisamente para defender que Jesús es una sola Persona. Si María solo es madre de 'una naturaleza', se cae en nestorianismo.",
    ),
    Pregunta(
        tema="Eucaristía",
        pregunta="La Eucaristía es solo un símbolo. Jesús hablaba metafóricamente cuando dijo 'esto es mi cuerpo'.",
        opciones=[
            "Sí, es puramente simbólico como cuando dijo 'yo soy la puerta'.",
            "En Jn 6 y en la Última Cena el lenguaje es realista. La Iglesia siempre lo entendió como presencia real, no mera metáfora.",
            "El pan se convierte en cuerpo solo espiritualmente, no realmente.",
            "Solo los sacerdotes pueden creer en la presencia real.",
        ],
        correcta=1,
        explicacion="En Jn 6 muchos discípulos se van precisamente porque el discurso es duro y realista. San Pablo habla de 'el cuerpo y la sangre del Señor' y de juicio por recibirlo indignamente (1 Cor 11).",
    ),
    Pregunta(
        tema="Sacramentos",
        pregunta="Los sacramentos son obras humanas que no salvan. Solo la fe salva.",
        opciones=[
            "Correcto. Los sacramentos son opcionales.",
            "Los sacramentos sonError: Software caused connection abort
